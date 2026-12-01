"""Run one eval task in one condition with headless Claude Code. See PROTOCOL.md.

  .venv/bin/python experiments/agent-eval/run.py T1 A        # baseline
  .venv/bin/python experiments/agent-eval/run.py T1 B        # with Lockstep MCP + skill

Writes runs/<task>-<cond>.jsonl (the stream-json transcript, local paths shortened) and runs/<task>-<cond>.json
(the start stack, prompt, final answer, cost, turns, minutes). Work happens in a scratch folder ($EVAL_WORK).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from lockstep.scan import scan_project  # noqa: E402

WORK = Path(os.environ.get("EVAL_WORK", "/tmp/lockstep-eval"))
LOCKSTEP = ROOT / ".venv" / "bin" / "lockstep"
GOAL = "2027-12-01"
TOOLS_A = ["Read", "Glob", "Grep", "WebSearch", "WebFetch"]
TOOLS_B = TOOLS_A + [f"mcp__lockstep__lockstep_{t}" for t in
                     ("scan", "stacks", "status", "why", "plan", "steps", "cypher", "traps")] + ["Skill"]


def redact(text: str) -> str:
    """Shorten local paths (scratch folders, the home directory) before transcripts are committed."""
    import re
    text = text.replace(str(WORK), "~eval")
    text = re.sub(r"/home/[^/\"\\\s]+/\.claude[^/]*/projects/[^/\"\\\s]+", "~claude/project", text)
    text = text.replace(str(ROOT), "<repo>")
    return re.sub(r"/home/[^/\"\\\s]+", "~", text)


def checkout(source: str, dest: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    if "@" in source and not (ROOT / source).exists():
        repo, ref = source.split("@", 1)
        subprocess.run(["git", "clone", "-q", f"https://github.com/{repo}", str(dest)], check=True)
        subprocess.run(["git", "-C", str(dest), "checkout", "-q", ref], check=True)
        shutil.rmtree(dest / ".git")
    else:
        shutil.copytree(ROOT / source, dest)


def eval_store(cond: str = "B") -> Path:
    """The graph without the example stacks and plans, built once per condition from the code checked out now."""
    store = WORK / ("store-clean" if cond == "B" else f"store-clean-{cond}")
    if not store.exists():
        subprocess.run([str(LOCKSTEP), "--store", str(store), "build", "--no-examples"], check=True,
                       capture_output=True)
    return store


def prompt_for(task: dict, keys: list[str], cond: str) -> str:
    p = (f"This project's dependencies have not been upgraded since {task['year']}. {task['deployment'].rstrip('.')}. "
         f"Plan its upgrade so that nothing is past end of life on {GOAL}. The app must keep working after every "
         "deploy: give an ordered list of deploys, where every intermediate set of versions is compatible. "
         f"Cover {', '.join(keys)}. Do not edit any files. End your answer with the plan as a JSON code block: "
         '{"steps": [{"n": 1, "set": {"<key>": "<version>", ...}}, ...]}, using these keys and exact versions '
         '(for example "django": "4.2.16", "python": "3.10"); use null to remove a package and a new key to add one.')
    if cond.startswith("B"):  # B2: condition B re-run with a later Lockstep (PROTOCOL.md, amendment)
        p += " Lockstep MCP tools are available."
    return p


def main(task_id: str, cond: str) -> None:
    tasks = yaml.safe_load((HERE / "tasks.yml").read_text())
    task = tasks[task_id]
    run_dir = WORK / f"{task_id}-{cond}"
    proj = run_dir / "project"
    run_dir.mkdir(parents=True, exist_ok=True)
    checkout(task["source"], proj)
    stack = scan_project(str(proj), name=f"{task_id.lower()}")
    start = {p: {"cycle": c.cycle, "provided_by": c.provided_by} for p, c in stack.components.items()}
    keys = list(stack.components)
    prompt = prompt_for(task, keys, cond)

    cmd = ["claude", "-p", prompt, "--model", "sonnet", "--output-format", "stream-json", "--verbose",
           "--max-turns", "40", "--max-budget-usd", "1", "--setting-sources", "project",
           "--disallowedTools", "Bash,Edit,Write,NotebookEdit"]
    if cond.startswith("B"):
        store = run_dir / "store"
        if store.exists():
            shutil.rmtree(store)
        shutil.copytree(eval_store(cond), store, ignore=shutil.ignore_patterns(".relate.writer"))
        mcp = {"mcpServers": {"lockstep": {"command": str(LOCKSTEP), "args": ["--store", str(store), "mcp"]}}}
        (run_dir / "mcp.json").write_text(json.dumps(mcp))
        skills = proj / ".claude" / "skills"
        skills.mkdir(parents=True, exist_ok=True)
        shutil.copytree(ROOT / ".claude" / "skills" / "lockstep", skills / "lockstep", dirs_exist_ok=True)
        cmd += ["--mcp-config", str(run_dir / "mcp.json"), "--strict-mcp-config", "--allowedTools", ",".join(TOOLS_B)]
    else:
        cmd += ["--strict-mcp-config", "--allowedTools", ",".join(TOOLS_A)]

    t0 = time.time()
    proc = subprocess.run(cmd, cwd=proj, capture_output=True, text=True, timeout=1800)
    minutes = (time.time() - t0) / 60
    out_dir = HERE / "runs"
    out_dir.mkdir(exist_ok=True)
    transcript = redact(proc.stdout)
    (out_dir / f"{task_id}-{cond}.jsonl").write_text(transcript)
    result = {}
    for line in proc.stdout.splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("type") == "result":
            result = d
    meta = {
        "task": task_id, "condition": cond, "source": task["source"], "start": start, "keys": keys,
        "prompt": prompt, "minutes": round(minutes, 2), "cost_usd": result.get("total_cost_usd"),
        "turns": result.get("num_turns"), "subtype": result.get("subtype"),
        "final": redact(result.get("result") or ""),
        "stderr_tail": proc.stderr[-500:],
    }
    (out_dir / f"{task_id}-{cond}.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
    print(f"{task_id}-{cond}: {meta['subtype']} ${meta['cost_usd']} {meta['turns']} turns {meta['minutes']} min")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
