"""Build the data the demo video shows: real CLI output and replays of a real agent session and a real check.

  .venv/bin/python video/build_scenes.py [path/to/claude-stream.jsonl] [--check path/to/check-result.json]

- `cli`: runs the lockstep CLI against data/store and keeps its exact output.
- `agent`: condenses a Claude Code `--output-format stream-json` transcript of an agent using the lockstep MCP
  server. Tool calls and results are taken from the transcript; local paths are shortened to ~/shop. The condensed
  session is also kept in video/agent-session.json so the replay can be checked against it.
- `check`: the text `lockstep check` printed for one repo of a claim sweep, rendered from that run's saved
  `check --json` result by the shipped printing code (`cli.cmd_check`, fed the saved scan, plan and verify results):
  nothing is scanned, planned or installed again. The text and where it came from are kept in
  video/check-replay.json. The closing "Next:" hint is dropped.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "video" / "scenes" / "data.json"
SESSION = ROOT / "video" / "agent-session.json"
CHECK = ROOT / "video" / "check-replay.json"
LOCKSTEP = [str(ROOT / ".venv" / "bin" / "lockstep")]
# the check the video replays: a held-out repo of the seventh claim sweep (Dec 5), chosen by rule (at least one Safe and
# one Unverified deploy, then the fewest deploys): the same repo as in the sixth run, whose counts it kept. The run's
# saved scan, plan and verify results (code 853155c), printed by today's `check` (Dec 6: its Python line no longer says
# "on x86 they can", which was false), so the video shows what check prints now
CHECK_SOURCE = {"run": "claim sweep, seventh run (Dec 5, 2026), held-out repos", "code": "853155c",
                "printed_by": "lockstep check as of Dec 6 (fd1f57e)", "results": "proof/claim-sweep/results.json"}

# The prompt given to `claude -p` for the recorded session (stream-json does not echo it)
AGENT_PROMPT = ("This shop app has not been upgraded since 2020. Get it off end-of-life versions, with a goal date of "
                "2027-12-01. Plan first and give me the plan in a short numbered list. Then do step 1 only: edit the "
                "files and mark the step done. Keep your final answer under 15 lines.")

CLI = [
    ["status", "priya-shop", "--on", "2026-12-01"],
    ["why", "priya-shop", "django=5.2"],
]


def run_cli() -> list[dict]:
    out = []
    for args in CLI:
        res = subprocess.run(LOCKSTEP + args, capture_output=True, text=True, cwd=ROOT, check=True)
        text = res.stdout.rstrip()
        text = text.replace("\n\n  run: lockstep plan priya-shop --target django=5.2", "")
        out.append({"cmd": "lockstep " + " ".join(args), "out": text})
    return out


def _short(path: str) -> str:
    return re.sub(r"/tmp/[^\s\"']*?/shop", "~/shop", path)


def condense(transcript: Path) -> dict:
    events, results, prompt, final = [], {}, None, None
    lines = [json.loads(line) for line in transcript.read_text().splitlines() if line.strip().startswith("{")]
    for d in lines:
        if d.get("type") == "user":
            for c in d["message"].get("content", []) if isinstance(d["message"].get("content"), list) else []:
                if c.get("type") == "tool_result":
                    content = c.get("content")
                    text = content if isinstance(content, str) else "".join(x.get("text", "") for x in content or [])
                    results[c["tool_use_id"]] = {"text": text, "error": bool(c.get("is_error"))}
        if d.get("type") == "result":
            final = d.get("result")
    for d in lines:
        if d.get("type") != "assistant":
            continue
        for c in d["message"]["content"]:
            if c["type"] != "tool_use":
                continue
            name, args = c["name"], c["input"]
            res = results.get(c["id"], {})
            if res.get("error") or name in ("ToolSearch", "Glob", "Read", "Skill", "mcp__lockstep__lockstep_stacks"):
                continue
            if name == "Grep":  # keep code searches made because of a plan's flags (e.g. Pillow 10 removed ANTIALIAS)
                if "antialias" not in str(args.get("pattern", "")).lower():
                    continue
                text = (res.get("text") or "").strip()
                hits = [] if not text or text.lower().startswith("no ") else [_short(x)[:90] for x in text.splitlines()[:3]]
                events.append({"tool": "Grep", "args": {"pattern": args["pattern"]}, "result": hits or ["no matches"]})
                continue
            try:
                data = json.loads(res.get("text") or "null")
            except json.JSONDecodeError:
                data = None
            short = name.replace("mcp__lockstep__", "")
            ev = {"tool": short, "args": {k: _short(v) if isinstance(v, str) else v for k, v in args.items()}}
            if short == "lockstep_scan" and data:
                ev["result"] = [" · ".join(f"{p} {c['cycle']}" + (" (OS)" if c["provided_by"] == "os" else "")
                                            for p, c in data["components"].items())]
            elif short == "lockstep_status" and data:
                when = f" by {args['on']}" if args.get("on") else ""
                ev["result"] = ["✗ " + ", ".join(f"{r['title']} {r['cycle']}" for r in data["components"] if r["past_eol"]) + f"  past end of life{when}"]
            elif short == "lockstep_plan" and data:
                ev["result"] = [f"{len(data['steps'])} steps, saved as {data['saved_as']}"] + [
                    f"{s['n']:>2}. {s['summary']}" + ("  [LOCKSTEP]" if s["lockstep"] else "")
                    + ("  [BREAKING]" if s.get("breaking") else "") + ("  [TEST]" if s.get("untested") else "")
                    for s in data["steps"]]
            elif short == "lockstep_mark_done" and data:
                ev["result"] = [f"done: {data['step']['summary']}"] + [f"stack now uses {m['new']}" for m in data["moved"]]
            elif name == "Edit":
                ev = {"tool": "Edit", "args": {"file": Path(args["file_path"]).name},
                      "result": [f"- {args['old_string']}", f"+ {args['new_string']}"]}
            elif data is not None:
                ev["result"] = [json.dumps(data)[:120]]
            events.append(ev)
    for d in lines:
        if d.get("type") == "user" and isinstance(d["message"].get("content"), str):
            prompt = d["message"]["content"]
    return {"prompt": prompt or AGENT_PROMPT, "events": events, "final": final}


def print_check(raw: Path) -> None:
    """Print `lockstep check <target>` as it printed in the run that saved `raw`. Runs in its own process (see
    render_check), since it stubs the scan, the verify and the store copy."""
    import shutil
    from lockstep import api, cli
    import lockstep.verify as V
    body = json.loads(raw.read_text())
    # verify's reason in today's wording: the run's code said "(no build of it for this platform)", but uv has no Python
    # 3.6 or 3.7 download for any platform (fd1f57e); the event is the same, uv found no such Python
    body["verify"] = json.loads(json.dumps(body["verify"]).replace(
        "(no build of it for this platform)", "(there is no uv download of it, and none is installed)"))
    shutil.copytree = lambda *a, **k: None  # nothing is planned or saved, so no store copy
    api.scan = lambda *a, **k: body["scan"]

    def saved_verify(*a, on_plan=None, **k):
        ver = dict(body["verify"], plan=body["plan"])
        if on_plan:
            on_plan(body["plan"])
        return ver
    V.verify = saved_verify
    cli.main(["check", body["target"]])


def render_check(raw: Path) -> dict:
    res = subprocess.run([sys.executable, __file__, "--print-check", str(raw)], capture_output=True, text=True,
                         cwd=ROOT, check=True)  # piped, so the CLI prints no colors
    text = res.stdout.rstrip()
    text = re.split(r"\n  Next: ", text)[0]
    target = json.loads(raw.read_text())["target"]
    return {**CHECK_SOURCE, "repo": target, "cmd": f"lockstep check {target}", "out": text}


def main() -> None:
    argv = sys.argv[1:]
    if argv[:1] == ["--print-check"]:
        print_check(Path(argv[1]))
        return
    if "--check" in argv:
        i = argv.index("--check")
        CHECK.write_text(json.dumps(render_check(Path(argv[i + 1])), indent=1, ensure_ascii=False) + "\n")
        del argv[i:i + 2]
    data = {"cli": run_cli()}
    # the whole store (the explorer loads only its core products)
    out = subprocess.run(LOCKSTEP + ["query", "MATCH (p:Product) WITH count(p) AS products MATCH (r:Release) "
                                     "WITH products, count(r) AS releases MATCH ()-[c:COMPATIBLE_WITH]->() "
                                     "RETURN products, releases, count(c) AS compat"], capture_output=True, text=True, check=True)
    data["graph"] = json.loads(out.stdout)[0]
    if argv:
        session = condense(Path(argv[0]))
        SESSION.write_text(json.dumps(session, indent=1, ensure_ascii=False) + "\n")
    if SESSION.exists():
        data["agent"] = json.loads(SESSION.read_text())
    if CHECK.exists():
        data["check"] = json.loads(CHECK.read_text())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
