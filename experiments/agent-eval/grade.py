"""Grade eval plans. See PROTOCOL.md. No LLM involved.

  .venv/bin/python experiments/agent-eval/grade.py            # grade every runs/*.json, write results.json + RESULTS.md
  .venv/bin/python experiments/agent-eval/grade.py --lockstep # also grade Lockstep's own plans (no agent) as a reference

Replays each plan's JSON from the scanned start stack and checks every intermediate stack against Lockstep's graph
(broken REQUIRES edges, OS-shipped runtimes, unknown versions, the end-of-life goal) and with `uv pip compile`.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from lockstep import graph as G  # noqa: E402
from lockstep.catalog import STORE_DIR, product_index  # noqa: E402
from lockstep.planner import OS_PRODUCTS, Planner, Subgraph  # noqa: E402
from lockstep.stack import Component, Stack, known_cycles, resolve_cycle  # noqa: E402

GOAL = dt.date(2027, 12, 1)
UV = ROOT / ".venv" / "bin" / "uv"
INDEX = product_index()
ALIASES = {"drf": "djangorestframework", "django-rest-framework": "djangorestframework", "node": "nodejs",
           "node.js": "nodejs", "postgres": "postgresql", "pg": "postgresql", "dart-sass": "sass", "psycopg2_binary": "psycopg2-binary"}
CODENAMES = {"buster": "10", "bullseye": "11", "bookworm": "12", "trixie": "13", "focal": "20.04", "jammy": "22.04",
             "noble": "24.04", "resolute": "26.04", "bionic": "18.04"}
NO_WHEEL = {"psycopg2", "mysqlclient"}  # source builds: uv would need a compiler to read metadata


def parse_plan(text: str) -> list[dict] | None:
    blocks = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    for b in reversed(blocks):
        try:
            data = json.loads(b)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and isinstance(data.get("steps"), list):
            return data["steps"]
    return None


def norm_key(k: str) -> str | None:
    k = k.strip().lower().replace("_", "-")
    k = ALIASES.get(k, k)
    return k if k in INDEX else None


def to_release(product: str, version) -> tuple[str | None, str]:
    """(release node name or None, exact version text)."""
    v = str(version).strip().lower().lstrip("v^~=>< ")
    v = CODENAMES.get(v, v)
    m = re.match(r"^\d+(\.\d+)*", v)
    if not m:
        return None, v
    v = m.group(0)
    known = known_cycles(product)
    if INDEX[product]["ecosystem"] == "pypi":
        c = resolve_cycle(product, v)
        if c in known:
            return f"{product}-{c}", v
    parts = v.split(".")
    for n in (3, 2, 1):
        c = ".".join(parts[:n])
        if len(parts) >= n and c in known:
            return f"{product}-{c}", v
    return None, v


def uv_check(state: dict[str, str], exact: dict[str, str], rel: dict) -> tuple[bool | None, str]:
    py = state.get("python")
    pkgs = [p for p in state if INDEX[p]["ecosystem"] == "pypi" and p not in NO_WHEEL]
    if not py or not pkgs:
        return None, "no Python or no PyPI packages"
    reqs = []
    for p in pkgs:
        version = exact.get(p) if exact.get(p, "").count(".") >= 2 else (rel[state[p]].get("latest") or "")
        reqs.append(f"{p}=={version}" if version else p)
    res = subprocess.run([str(UV), "pip", "compile", "-", "--python-version", rel[py]["cycle"], "--no-header", "--quiet"],
                         input="\n".join(reqs) + "\n", capture_output=True, text=True, timeout=180)
    if res.returncode == 0:
        return True, ""
    msg = [line.strip() for line in res.stderr.splitlines() if line.strip()]
    return False, " ".join(msg[:4])[:300]


def grade(start: dict[str, dict], steps: list[dict] | None, conn) -> dict:
    comps = {p: Component(c["cycle"], c["provided_by"]) for p, c in start.items()}
    stack = Stack(name="eval", components=comps)
    products = list(comps) + [p for p in INDEX if INDEX[p]["ecosystem"] in ("pypi", "npm")]
    sub = Subgraph.load(conn, sorted(set(products)))
    pl = Planner(sub, stack, GOAL)
    rel = sub.releases
    out = {"parsed": steps is not None, "steps": 0, "broken_stacks": 0, "untested_pairs": 0, "uv_fail": 0,
           "uv_checked": 0, "skipped_feature_releases": 0, "issues": [], "goal_met": False, "safe": False,
           "safe_if_undeclared": False}
    if steps is None:
        out["issues"].append("no JSON plan found")
        return out
    state = dict(pl.start)
    exact: dict[str, str] = {}
    provided = dict(pl.provided)
    os_p = pl.os_product
    untested_seen: set = set()
    for i, st in enumerate(steps, 1):
        changes = st.get("set") or {}
        explicit = set()
        before = dict(state)
        for key, value in changes.items():
            p = norm_key(key)
            if p is None:
                continue  # not in the catalog: not graded
            explicit.add(p)
            if value is None or str(value).strip().lower() in ("remove", "removed", "none", "null", ""):
                state.pop(p, None)
                continue
            name, v = to_release(p, value)
            if name is None or name not in rel:
                out["issues"].append(f"step {i}: {p} {value} is not a release the graph knows")
                state.pop(p, None)
                out.setdefault("unknown", 0)
                out["unknown"] = out.get("unknown", 0) + 1
                continue
            state[p] = name
            exact[p] = v
            provided.setdefault(p, "self")
        # an OS step moves what the stack takes from the OS, unless the plan set it
        if os_p and os_p in explicit and os_p in state:
            shipped = sub.ships.get(state[os_p], {})
            for q, by in provided.items():
                if by == "os" and q not in OS_PRODUCTS and q in state and q not in explicit:
                    opts = sorted((o for o in shipped.get(q, [])), key=lambda n: tuple(int(x) for x in rel[n]["cycle"].split(".")))
                    if opts:
                        state[q] = opts[0]
        broken = []
        # T1-style stacks upgrade the OS in place: do-release-upgrade goes one LTS at a time
        if os_p and provided.get("python") == "os" and before.get(os_p) != state.get(os_p) and os_p in state:
            if sub.next_of.get(before[os_p]) != state[os_p]:
                broken.append(f"{before[os_p]} → {state[os_p]} skips a release (in-place upgrade)")
        for p in ("django", "wagtail"):
            if p in before and p in state and before[p] != state[p]:
                rs = sub.by_product.get(p, [])
                if before[p] in rs and state[p] in rs:
                    out["skipped_feature_releases"] += max(0, rs.index(state[p]) - rs.index(before[p]) - 1)
        for a, b in pl.broken_edges(state):
            if (a, b) in sub.undeclared:
                if (a, b) not in untested_seen:
                    untested_seen.add((a, b))
                    out["untested_pairs"] += 1
                    out.setdefault("untested", []).append(f"step {i}: {a} with {b}")
                continue
            req = sub.requires.get(a, {}).get(rel[b]["product"], {})
            broken.append(f"{a} with {b} (declares {req.get('spec', '?')})")
        if os_p and os_p in state:
            shipped = sub.ships.get(state[os_p], {})
            for q, by in provided.items():
                if by == "os" and q in state and q not in OS_PRODUCTS and state[q] not in shipped.get(q, []) \
                        and not (state[os_p] == pl.start.get(os_p) and state[q] == pl.start.get(q)):
                    broken.append(f"{state[q]} is not what {state[os_p]} ships")
        if broken:
            out["broken_stacks"] += 1
            out["issues"].append(f"step {i}: " + "; ".join(broken[:3]))
        ok, why = uv_check(state, exact, rel)
        if ok is not None:
            out["uv_checked"] += 1
            if not ok:
                out["uv_fail"] += 1
                out["issues"].append(f"step {i}: uv: {why}")
    out["steps"] = len(steps)
    unmet = pl.unmet(state)
    out["goal_met"] = not unmet
    if unmet:
        out["issues"].append("end state: " + ", ".join(f"{state[p]}" for p in unmet) + " past end of life or deprecated")
    out["safe_if_undeclared"] = out["goal_met"] and out["broken_stacks"] == 0 and not out.get("unknown")
    out["safe"] = out["safe_if_undeclared"] and out["untested_pairs"] == 0
    out["end"] = state
    return out


def lockstep_steps(start: dict, conn) -> list[dict]:
    comps = {p: Component(c["cycle"], c["provided_by"]) for p, c in start.items()}
    sub = Subgraph.load(conn, list(comps))
    plan = Planner(sub, Stack(name="ref", components=comps), GOAL).search()
    out = []
    for s in plan.steps:
        sets = {}
        for a, b in s.moves:
            pa, pb = sub.releases[a]["product"], sub.releases[b]["product"]
            if pa != pb:
                sets[pa] = None
            sets[pb] = sub.releases[b]["cycle"]
        out.append({"n": s.n, "set": sets})
    return out


def write_results_md(results: list[dict]) -> None:
    names = {"A": "A: Claude Code (Sonnet) + web", "B": "B: A + Lockstep MCP and skill (morning runs)",
             "B2": "B2: B re-run with today's Lockstep", "L": "Lockstep alone (no agent)"}
    conds = [c for c in ("A", "B", "B2", "L") if any(r["condition"] == c for r in results)]
    tasks = sorted({r["task"] for r in results})
    by = {(r["task"], r["condition"]): r for r in results}

    def agg(c):
        rs = [by[(t, c)] for t in tasks if (t, c) in by]
        return {
            "n": len(rs), "safe": sum(r["safe"] for r in rs), "safe_u": sum(r["safe_if_undeclared"] for r in rs),
            "goal": sum(r["goal_met"] for r in rs), "broken": sum(r["broken_stacks"] for r in rs),
            "stacks": sum(r["steps"] for r in rs), "untested": sum(r["untested_pairs"] for r in rs),
            "skips": sum(r["skipped_feature_releases"] for r in rs), "uv_fail": sum(r["uv_fail"] for r in rs),
            "uv_checked": sum(r["uv_checked"] for r in rs),
            "cost": sum((r.get("cost_usd") or 0) for r in rs), "minutes": sum((r.get("minutes") or 0) for r in rs),
        }
    a = {c: agg(c) for c in conds}
    lines = ["# Agent eval results", "",
             "Graded by `grade.py` (no LLM) as defined in [PROTOCOL.md](PROTOCOL.md). One run per task and condition. A plan "
             "**the graph passes** has the goal met, and every intermediate stack fully declared-compatible in Lockstep's "
             "graph (PROTOCOL.md, written first, calls it \"safe\"; `lockstep check` keeps *Safe* for a deploy where "
             "verify started the app).", "",
             "| | " + " | ".join(names[c] for c in conds) + " |", "|---|" + "---|" * len(conds)]
    rowdefs = [
        ("**Plans the graph passes** (goal met, every intermediate stack fully declared-compatible)", lambda x: f"**{x['safe']} of {x['n']}**"),
        ("Plans the graph passes if undeclared support holds", lambda x: f"{x['safe_u']} of {x['n']}"),
        ("Goal met (nothing past end of life on 2027-12-01)", lambda x: f"{x['goal']} of {x['n']}"),
        ("Intermediate stacks with a broken edge", lambda x: f"{x['broken']} of {x['stacks']}"),
        ("Untested pairs (UNDECLARED edges relied on)", lambda x: f"{x['untested']}"),
        ("Django/Wagtail feature releases skipped", lambda x: f"{x['skips']}"),
        ("Stacks uv could not resolve", lambda x: f"{x['uv_fail']} of {x['uv_checked']}"),
        ("Cost (notional, Claude Code)", lambda x: f"${x['cost']:.2f}"),
        ("Minutes", lambda x: f"{x['minutes']:.1f}"),
    ]
    for label, f in rowdefs:
        lines.append(f"| {label} | " + " | ".join(f(a[c]) for c in conds) + " |")
    lines += ["", "## Per task", "", "| task | condition | passes | goal | steps | broken stacks | untested | skips | uv fails | first issues |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for t in tasks:
        for c in conds:
            r = by.get((t, c))
            if not r:
                continue
            issues = "; ".join(r["issues"][:2] + r.get("untested", [])[:2]).replace("|", "\\|")[:240]
            lines.append(f"| {t} | {c} | {'yes' if r['safe'] else 'no'} | {'yes' if r['goal_met'] else 'no'} | {r['steps']} | "
                         f"{r['broken_stacks']} | {r['untested_pairs']} | {r['skipped_feature_releases']} | "
                         f"{r['uv_fail']}/{r['uv_checked']} | {issues} |")
    as_run = HERE / "results-as-run.json"
    if as_run.exists():
        old = json.loads(as_run.read_text())
        safe = lambda rs, c: f"{sum(r['safe'] for r in rs if r['condition'] == c)} of {sum(r['condition'] == c for r in rs)}"
        broken = lambda rs, c: (f"{sum(r['broken_stacks'] for r in rs if r['condition'] == c)} of "
                                f"{sum(r['steps'] for r in rs if r['condition'] == c)}")
        lines += ["", "## Graded at run time, and regraded today", "",
                  "The graph keeps learning. After the morning runs it gained two facts that break real deploys and "
                  "that no package declares: psycopg2 2.9 breaks Django 3.0 (found by the CI proof in `proof/`), and "
                  "react-scripts 4 can't build on Node.js 17+. Two morning B plans followed that day's graph and now "
                  "fail the check. B2 re-runs condition B once per task with Lockstep as of the evening (see the "
                  "amendment in PROTOCOL.md); the morning runs stay as they are.", "",
                  "| | A: Claude Code + web | B: + Lockstep, morning | B2: + Lockstep, evening | Lockstep alone, today |",
                  "|---|---|---|---|---|",
                  "| Stacks `uv pip compile` can't resolve (independent of the graph) | "
                  + " | ".join(f"{x['uv_fail']} of {x['uv_checked']}" for x in (agg('A'), agg('B'), agg('B2'), agg('L'))) + " |",
                  f"| Plans the graph of their run passes (pre-registered) | {safe(old, 'A')} | {safe(old, 'B')} | {safe(old, 'B2')} | {safe(old, 'L')} |",
                  f"| Plans today's graph passes | {safe(results, 'A')} | {safe(results, 'B')} | {safe(results, 'B2')} | {safe(results, 'L')} |",
                  f"| Intermediate stacks with a broken edge, today's graph | {broken(results, 'A')} | {broken(results, 'B')} | {broken(results, 'B2')} | {broken(results, 'L')} |",
                  "| Cost, time (6 runs) | " + " | ".join(f"${x['cost']:.2f}, {x['minutes']:.1f} min" for x in (agg('A'), agg('B'), agg('B2'))) + " | $0 |"]
    lines += ["", "## Notes", "",
              "- Plans with Lockstep are longer (102 intermediate stacks against 69) because they go through each Django and "
              "Wagtail feature release, as those projects' docs recommend. The baseline skipped 29 of them.",
              "- T3 (bakerydemo) has no fully declared end state: no django-storages release declares Django 5.2. Every "
              "condition's best there is one untested pair, which Lockstep flags as a TEST step.",
              "- Checks 1–4 use the same graph Lockstep plans with (see PROTOCOL.md), so they favour Lockstep; the uv "
              "column does not, and it is the only check here that is independent of Lockstep. uv resolves without the "
              "graph, but the grader replays only the pins of packages in Lockstep's catalog, so uv sees only those.",
              "- The catalog widened from 46 to 192 products on Dec 1 (docs/coverage.md), so the grader now replays pins "
              "it used to skip. Condition A's plans pin two of the new packages, and both checks see more of their "
              "mistakes: uv can't resolve 4 of A's 69 stacks (was 1; T5-A pins MarkupSafe 2.0.1 with Werkzeug 2.2.3, "
              "which needs >=2.1.1), and A falls from 3 to 1 plans today's graph passes (T5-A that break; T4-A keeps "
              "Flask-SQLAlchemy 2.5, which declares Python up to 3.7, on 3.8 and 3.12). B, B2 and Lockstep's own plans "
              "are unchanged.",
              "- Dec 2, evening: the graph got stricter. A bare `>=` bound in a package's requirements now counts only "
              "for the majors released when it was written (Channels 3.0.4's `Django>=2.2` predates Django 4), and four "
              "breaks checked in the published wheels are curated facts (MarkupSafe 2.1, Python 3.10, Jinja2 3.1 and "
              "itsdangerous 2.1 with older dependents). Regraded with it: B's and B2's T6 plans keep Channels 3.0 through "
              "Django 4.0-5.0, now 4 undeclared pairs each, so B falls from 3 to 2 and B2 from 5 to 4 plans today's "
              "graph passes; A stays at 1, Lockstep's own plans at 5 of 6 (94 stacks, down from 103, as adjacent library "
              "bumps now share a deploy). The uv row is unchanged.",
              "- Dec 5: regraded with that day's code and graph. Lockstep's own plans: 92 stacks (was 94), still 5 of 6 "
              "passing, and no agent plan's grade changes. T1 is 13 deploys, not 14: webpack 4.47.0 runs on Node.js 18 "
              "and later (webpack#17628), so there is no webpack 5 step, and the Node.js step installs 4.47.0. T6 is 17, "
              "not 18: since Dec 4 (commit 475b480), a library whose only statement about Python is its classifiers is "
              "kept when every release that declares the new Python is past a breaking release, so Celery 4.4, which "
              "the start stack already runs undeclared on Python 3.9, stays instead of crossing Celery 5. The plans "
              "don't depend on machine load: T6 planned the same twice, and at each commit of a bisect.",
              "- Dec 6: Django's docs give each Django release a database floor with no ceiling (\"PostgreSQL 10 and "
              "higher\"); read like a bare `>=` bound, it now counts only for the database releases out by that Django "
              "release's end of life. Regraded with it, no plan's grade changes. B's and B2's T3 plans run Django 4.0 on "
              "PostgreSQL 16 (which came out after Django 4.0's end of life), one more undeclared pair each. Lockstep's "
              "own T3 plan moves PostgreSQL up with Django (9.6 to 10, 11, then 16), 38 deploys: 94 stacks (was 92).",
              "- Audit before publishing: the first grading counted 7 broken stacks in T1-A that were the grader's fault. "
              "psycopg2 2.9.10 declares Python 3.8, but the graph had grouped it with 2.9.11-2.9.12 by its Windows-only "
              "wheels. The graph now reads only Linux wheels, and every plan, A, B and Lockstep's own, was regraded with it.",
              "- One run per cell: this is a small sample, not a benchmark."]
    (HERE / "RESULTS.md").write_text("\n".join(lines) + "\n")


def start_stack(meta: dict) -> dict:
    """The task's start stack under the current graph. The components are the ones recorded at run time (the agent
    was asked to cover exactly those), but their release lines may have been split since: re-scan the checkout, if
    it is still on disk, for each component's current part; else map each recorded line to its newest part."""
    import os
    from lockstep.scan import scan_project
    recorded = meta["start"]
    out = {p: {"cycle": resolve_cycle(p, c["cycle"]), "provided_by": c["provided_by"]} for p, c in recorded.items()}
    proj = Path(os.environ.get("EVAL_WORK", "/tmp/lockstep-eval")) / f"{meta['task']}-{meta['condition']}" / "project"
    if proj.exists():
        st = scan_project(str(proj), name="regrade")
        for p, c in st.components.items():
            if p in recorded:
                out[p] = {"cycle": c.cycle, "provided_by": recorded[p]["provided_by"]}
    return out


def main() -> None:
    results = []
    with G.open_store(STORE_DIR, read_only=True) as conn:
        for path in sorted((HERE / "runs").glob("*.json")):
            meta = json.loads(path.read_text())
            meta["start"] = start_stack(meta)
            steps = parse_plan(meta.get("final") or "")
            g = grade(meta["start"], steps, conn)
            results.append({"task": meta["task"], "condition": meta["condition"], "cost_usd": meta.get("cost_usd"),
                            "minutes": meta.get("minutes"), "turns": meta.get("turns"), **g})
        if "--lockstep" in sys.argv:
            seen = set()
            for path in sorted((HERE / "runs").glob("*.json")):
                meta = json.loads(path.read_text())
                if meta["task"] in seen:
                    continue
                seen.add(meta["task"])
                meta["start"] = start_stack(meta)
                g = grade(meta["start"], lockstep_steps(meta["start"], conn), conn)
                results.append({"task": meta["task"], "condition": "L", "cost_usd": 0, "minutes": None, "turns": None, **g})
    (HERE / "results.json").write_text(json.dumps(results, indent=1, default=str) + "\n")
    write_results_md(results)
    for r in results:
        print(f"{r['task']}-{r['condition']}: passes={r['safe']} (if undeclared ok: {r['safe_if_undeclared']}) "
              f"goal={r['goal_met']} steps={r['steps']} broken={r['broken_stacks']} untested={r['untested_pairs']} "
              f"skips={r['skipped_feature_releases']} uv_fail={r['uv_fail']}/{r['uv_checked']} "
              f"${r['cost_usd']}  {r['issues'][:2]}")


if __name__ == "__main__":
    main()
