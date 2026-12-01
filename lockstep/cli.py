"""lockstep: the upgrade order your stack can actually take, and why.

  lockstep status priya-shop                 what is past end of life, what conflicts
  lockstep why priya-shop django=5.2         what blocks a target release, and what unblocks it
  lockstep plan priya-shop --save            the safe order of upgrades, saved into the graph
  lockstep steps priya-shop                  the saved plan and its progress
  lockstep done priya-shop 1                 mark step 1 done and move the stack forward
  lockstep scan ./my-project --save          read a project's files into a stack
  lockstep query "MATCH ..."                 any Cypher against the store
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

from . import graph as G
from .catalog import ROOT, STORE_DIR

EXAMPLES_DIR = ROOT / "examples"

_TTY = sys.stdout.isatty()


def _c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if _TTY else text


def bold(t): return _c("1", t)
def dim(t): return _c("2", t)
def red(t): return _c("31", t)
def green(t): return _c("32", t)
def yellow(t): return _c("33", t)
def cyan(t): return _c("36", t)


def _date(s: str | None, default: dt.date) -> dt.date:
    return dt.date.fromisoformat(s) if s else default


def _default_until() -> dt.date:
    today = dt.date.today()
    try:
        return today.replace(year=today.year + 1)
    except ValueError:  # 29 February
        return today + dt.timedelta(days=365)


def _jsonable(o):
    if isinstance(o, (dt.date, dt.datetime)):
        return o.isoformat()
    if hasattr(o, "to_native"):
        return _jsonable(o.to_native())
    if hasattr(o, "isoformat"):
        return o.isoformat()
    return str(o)


def _print_json(data) -> None:
    print(json.dumps(data, indent=2, default=_jsonable))


def _parse_target(t: str) -> tuple[str, str]:
    for sep in ("==", "=", "@"):
        if sep in t:
            p, v = t.split(sep, 1)
            return p.strip().lower(), v.strip()
    if "-" in t:
        p, v = t.rsplit("-", 1)
        return p.lower(), v
    raise SystemExit(f"target must look like django=5.2 (got {t!r})")


def _load_stack_from_store(conn, name: str):
    from .stack import Component, Stack

    rows = G.rows(conn, """
        MATCH (s:Stack {name: $name})-[u:USES]->(r:Release)
        RETURN s.description AS description, s.source AS source, r.product AS product, r.cycle AS cycle,
               u.provided_by AS provided_by""", {"name": name})
    if not rows:
        names = [r["name"] for r in G.rows(conn, "MATCH (s:Stack) RETURN s.name AS name ORDER BY name")]
        raise SystemExit(f"no stack named {name!r} in the store. Stacks: {', '.join(names) or 'none'}")
    comps = {r["product"]: Component(r["cycle"], r["provided_by"] or "self") for r in rows}
    return Stack(name=name, components=comps, description=rows[0]["description"] or "", source=rows[0]["source"] or "")


# --------------------------------------------------------------------------
# commands
# --------------------------------------------------------------------------

def cmd_fetch(args) -> None:
    from .fetch import fetch_all
    fetch_all(args.only)
    print(green("fetched into data/raw/"))


def cmd_build(args) -> None:
    from .build import build_store
    from .stack import load_stack

    counts = build_store(Path(args.store))
    print(green("built ") + f"{args.store}: " + ", ".join(f"{v} {k}" for k, v in counts.items()))
    if not args.no_examples:
        with G.open_store(args.store) as conn:
            for path in sorted(EXAMPLES_DIR.glob("*.yml")):
                st = load_stack(path)
                G.save_stack(conn, st)
                print(f"  stack {st.name} from {path.relative_to(ROOT)}")
                if args.plans:
                    plan = _make_plan(conn, st, _default_until() if not args.until else dt.date.fromisoformat(args.until), {})
                    _save_plan(conn, plan)
                    print(f"  plan for {st.name}: {len(plan.steps)} steps")


def cmd_stacks(args) -> None:
    with G.open_store(args.store, read_only=True) as conn:
        rows = G.rows(conn, """
            MATCH (s:Stack)
            OPTIONAL MATCH (s)-[:USES]->(r:Release)
            WITH s, count(r) AS components
            OPTIONAL MATCH (s)<-[:FOR]-(p:Plan)
            RETURN s.name AS name, s.description AS description, components, p.steps AS plan_steps
            ORDER BY name""")
    if args.json:
        return _print_json(rows)
    for r in rows:
        plan = f", saved plan: {r['plan_steps']} steps" if r["plan_steps"] else ""
        print(f"{bold(r['name'])}  {dim(r['description'] or '')}  ({r['components']} components{plan})")


def cmd_add_stack(args) -> None:
    from .stack import load_stack
    st = load_stack(args.file)
    with G.open_store(args.store) as conn:
        G.save_stack(conn, st)
    print(green("saved ") + f"stack {st.name} ({len(st.components)} components)")


def cmd_scan(args) -> None:
    from .scan import scan_project
    st = scan_project(Path(args.path), name=args.name)
    if args.json:
        _print_json({"name": st.name, "components": {p: vars(c) for p, c in st.components.items()}, "notes": st.notes})
    else:
        print(bold(f"stack {st.name}") + dim(f"  (from {args.path})"))
        for p, c in st.components.items():
            extra = dim(" (from the OS packages)") if c.provided_by == "os" else ""
            print(f"  {p:<22} {c.cycle}{extra}")
        for n in st.notes:
            print(dim(f"  note: {n}"))
    if args.save:
        with G.open_store(args.store) as conn:
            G.save_stack(conn, st)
        print(green("saved ") + f"stack {st.name} to the store")
    if args.write:
        Path(args.write).write_text(st.to_yaml())
        print(green("wrote ") + args.write)


def cmd_status(args) -> None:
    on = _date(args.on, dt.date.today())
    with G.open_store(args.store, read_only=True) as conn:
        _load_stack_from_store(conn, args.stack)
        status = G.rows(conn, G.STATUS, {"stack": args.stack, "on": on.isoformat()})
        conflicts = G.rows(conn, G.CONFLICTS, {"stack": args.stack})
    if args.json:
        return _print_json({"stack": args.stack, "on": on, "components": status, "unverified_pairs": conflicts})
    print(bold(f"{args.stack}") + dim(f" on {on.isoformat()}"))
    for r in status:
        eol = G.to_date(r["effective_eol"])
        if r["past_eol"]:
            mark, when = red("✗ end of life"), eol.isoformat()
        elif eol:
            mark, when = green("✓ supported"), f"until {eol.isoformat()}"
        else:
            mark, when = dim("· no end-of-life date"), ""
        note = ""
        if r["patched_by"] and G.to_date(r["upstream_eol"]) and eol and G.to_date(r["upstream_eol"]) < eol:
            note = dim(f"  (upstream ended {G.to_date(r['upstream_eol']).isoformat()}; {r['patched_by']} patches it until {eol.isoformat()})")
        print(f"  {r['title']:<24} {r['cycle']:<7} {mark} {when}{note}")
    if conflicts:
        print(bold("\nPairs the graph does not vouch for") + dim(" (they run today, so the planner tolerates them):"))
        for c in conflicts:
            print(f"  {c['release']} × {c['conflicts_with']}: declares {c['requires']} ({c['evidence']})")


def cmd_why(args) -> None:
    product, cycle = _parse_target(args.target)
    target = f"{product}-{cycle}"
    with G.open_store(args.store, read_only=True) as conn:
        stack = _load_stack_from_store(conn, args.stack)
        exists = G.rows(conn, "MATCH (r:Release {name: $n}) RETURN r.name AS n, r.eol AS eol, r.latest AS latest", {"n": target})
        if not exists:
            cycles = [r["c"] for r in G.rows(conn, "MATCH (r:Release {product: $p}) RETURN r.cycle AS c ORDER BY r.released", {"p": product})]
            raise SystemExit(f"no release {target} in the graph. {product} releases: {', '.join(cycles) or 'none'}")
        constraints = G.rows(conn, G.WHY, {"stack": args.stack, "target": target})
        os_routes = {}
        for c in constraints:
            if not c["satisfied"] and c["provided_by"] == "os":
                os_routes[c["product"]] = G.rows(conn, G.WHY_OS, {"stack": args.stack, "target": target, "product": c["product"]})
        dependents = G.rows(conn, G.DEPENDENTS, {"stack": args.stack, "product": product, "candidate": target})
    if args.json:
        return _print_json({"target": target, "constraints": constraints, "os_routes": os_routes, "dependents": dependents})
    blocked = [c for c in constraints if not c["satisfied"]]
    broke = [d for d in dependents if not d["still_ok"]]
    head = red("blocked") if blocked or broke else green("not blocked")
    print(bold(f"{target}") + f" on stack {args.stack}: {head}")
    for c in constraints:
        ok = green("✓") if c["satisfied"] else red("✗")
        print(f"  {ok} needs {c['requires']}; you run {c['title']} {c['current']}" + dim(f"  [{c['evidence']}] {c['source']}"))
        if not c["satisfied"]:
            routes = os_routes.get(c["product"])
            if routes:
                r0 = routes[0]
                print(f"      your {c['title']} comes from the OS: {r0['os_product'].capitalize()} {r0['os_cycle']} is the first release that ships "
                      f"{c['title']} {r0['ships']} ({r0['package']})")
            elif c["works_with"]:
                print(f"      works with {c['title']} {', '.join(c['works_with'])}")
    if broke:
        print(bold("  and moving to it would break:"))
        for d in broke:
            print(f"  {red('✗')} {d['release']} declares {d['requires']}" + dim(f"  [{d['evidence']}] {d['source']}"))
    if blocked or broke:
        print(dim(f"\n  run: lockstep plan {args.stack} --target {product}={cycle}"))


def _make_plan(conn, stack, until, targets):
    from .planner import make_plan
    return make_plan(conn, stack, until, targets)


def _save_plan(conn, plan) -> str:
    name = f"{plan.stack}-plan"
    steps = []
    for s in plan.steps:
        body = "\n".join(["Why now:"] + [f"- {w}" for w in s.why] + ["", "Safe because:"] + [f"- {w}" for w in s.safe])
        steps.append({"n": s.n, "action": s.action, "summary": s.summary, "why": " ".join(s.why), "body": body,
                      "moves": [{"from": a, "to": b} for a, b in s.moves]})
    conn.execute(G.SAVE_PLAN, {"stack": plan.stack, "name": name, "created": dt.date.today().isoformat(),
                               "goal": _goal_text(plan), "until": plan.until.isoformat(), "steps": steps})
    links = [{"step": f"{name}-{s.n}", "release": b["release"], "reason": b["reason"], "source": b["source"]}
             for s in plan.steps for b in s.because]
    if links:
        conn.execute(G.LINK_STEP_REASONS, {"links": links})
    pairs = [{"a": f"{name}-{a.n}", "b": f"{name}-{b.n}"} for a, b in zip(plan.steps, plan.steps[1:])]
    if pairs:
        conn.execute(G.LINK_STEP_ORDER, {"pairs": pairs})
    return name


def _goal_text(plan) -> str:
    goal = f"nothing past end of life on {plan.until.isoformat()}, no deprecated packages"
    if plan.targets:
        goal += ", " + ", ".join(f"{p} {v}+" for p, v in plan.targets.items())
    return goal


def cmd_plan(args) -> None:
    until = _date(args.until, _default_until())
    targets = dict(_parse_target(t) for t in (args.target or []))
    with G.open_store(args.store, read_only=not args.save) as conn:
        stack = _load_stack_from_store(conn, args.stack)
        plan = _make_plan(conn, stack, until, targets)
        saved = _save_plan(conn, plan) if args.save and plan.steps else None
    if args.json:
        return _print_json({
            "stack": plan.stack, "goal": _goal_text(plan), "start": plan.start, "end": plan.end,
            "problems": plan.problems,
            "steps": [{"n": s.n, "track": s.track, "action": s.action, "summary": s.summary,
                       "moves": [{"from": a, "to": b} for a, b in s.moves], "why": s.why, "safe": s.safe,
                       "because": s.because} for s in plan.steps],
            "saved_as": saved,
        })
    print(bold(f"Plan for {plan.stack}") + dim(f"  goal: {_goal_text(plan)}"))
    if not plan.steps and not plan.problems:
        print(green("  nothing to do: the stack already meets the goal"))
    track = None
    for s in plan.steps:
        if s.track != track:
            track = s.track
            print(cyan(f"\n  [{track}]"))
        tag = yellow(" LOCKSTEP") if s.n_primary < len(s.moves) else ""
        print(f"  {bold(str(s.n) + '.')} {s.summary}{tag}")
        for w in s.why:
            print(f"      {dim('why:')} {w}")
        if args.verbose:
            for w in s.safe:
                print(f"      {dim('ok: ')} {w}")
    for p in plan.problems:
        print(red(f"  problem: {p}"))
    if plan.end:
        changed = [(p, plan.start.get(p), r) for p, r in plan.end.items() if plan.start.get(p) != r]
        if changed:
            print(bold("\n  Result: ") + ", ".join(f"{r}" for _, _, r in changed))
    if saved:
        print(green(f"\n  saved as {saved}") + dim(f"  (lockstep steps {plan.stack}; lockstep done {plan.stack} 1)"))
    elif plan.steps:
        print(dim(f"\n  add --save to store the plan in the graph, -v to see why each step is safe"))


def cmd_steps(args) -> None:
    with G.open_store(args.store, read_only=True) as conn:
        rows = G.rows(conn, G.PLAN_STEPS, {"stack": args.stack})
    if args.json:
        return _print_json(rows)
    if not rows:
        print(f"no saved plan for {args.stack}; run: lockstep plan {args.stack} --save")
        return
    print(bold(rows[0]["plan"]) + dim(f"  goal: {rows[0]['goal']}"))
    for r in rows:
        mark = green("✓ done") if r["status"] == "done" else dim("· todo")
        print(f"  {r['n']:>2}. {mark}  {r['summary']}")


def cmd_done(args) -> None:
    with G.open_store(args.store) as conn:
        marked = G.rows(conn, G.MARK_STEP, {"stack": args.stack, "n": args.n, "status": "done",
                                            "today": dt.date.today().isoformat()})
        if not marked:
            raise SystemExit(f"no step {args.n} in the saved plan for {args.stack}")
        moved = G.rows(conn, G.APPLY_STEP, {"stack": args.stack, "n": args.n})
    print(green("done ") + marked[0]["summary"])
    for m in moved:
        print(dim(f"  stack now uses {m['new']} instead of {m['old']}"))


def cmd_query(args) -> None:
    with G.open_store(args.store, read_only=not args.write) as conn:
        rows = G.rows(conn, args.cypher)
    _print_json(rows)


def cmd_export_web(args) -> None:
    from .export import export_web
    out = export_web(Path(args.store), Path(args.out))
    print(green("wrote ") + str(out))


def cmd_mcp(args) -> None:
    from .mcp_server import serve
    serve(args.store)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="lockstep", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--store", default=str(STORE_DIR), help="Relate store (default: data/store, a markdown-vault directory)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("fetch", help="refresh data/raw from the public sources")
    p.add_argument("--only", nargs="*", help="only these catalog products")
    p.set_defaults(fn=cmd_fetch)

    p = sub.add_parser("build", help="rebuild the store from data/raw and load examples/*.yml")
    p.add_argument("--no-examples", action="store_true")
    p.add_argument("--plans", action="store_true", help="also plan and save a plan for each example stack")
    p.add_argument("--until", help="goal date for --plans")
    p.set_defaults(fn=cmd_build)

    p = sub.add_parser("stacks", help="list stacks in the store")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_stacks)

    p = sub.add_parser("add-stack", help="load a stack YAML file into the store")
    p.add_argument("file")
    p.set_defaults(fn=cmd_add_stack)

    p = sub.add_parser("scan", help="read a project directory into a stack")
    p.add_argument("path")
    p.add_argument("--name")
    p.add_argument("--save", action="store_true", help="save the stack into the store")
    p.add_argument("--write", metavar="FILE", help="write the stack as YAML")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_scan)

    p = sub.add_parser("status", help="end-of-life status of a stack")
    p.add_argument("stack")
    p.add_argument("--on", help="date to check (default today)")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_status)

    p = sub.add_parser("why", help="what blocks a target release")
    p.add_argument("stack")
    p.add_argument("target", help="e.g. django=5.2")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_why)

    p = sub.add_parser("plan", help="the safe order of upgrades")
    p.add_argument("stack")
    p.add_argument("--until", help="nothing may reach end of life before this date (default: one year from today)")
    p.add_argument("--target", action="append", help="also reach this release, e.g. django=5.2 (repeatable)")
    p.add_argument("--save", action="store_true", help="store the plan in the graph")
    p.add_argument("-v", "--verbose", action="store_true", help="show why each step is safe")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_plan)

    p = sub.add_parser("steps", help="the saved plan and its progress")
    p.add_argument("stack")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_steps)

    p = sub.add_parser("done", help="mark a step done and move the stack forward")
    p.add_argument("stack")
    p.add_argument("n", type=int)
    p.set_defaults(fn=cmd_done)

    p = sub.add_parser("query", help="run Cypher against the store (JSON out)")
    p.add_argument("cypher")
    p.add_argument("--write", action="store_true", help="allow writes")
    p.set_defaults(fn=cmd_query)

    p = sub.add_parser("export-web", help="export the graph for the browser explorer")
    p.add_argument("--out", default=str(ROOT / "web" / "graph.json"))
    p.set_defaults(fn=cmd_export_web)

    p = sub.add_parser("mcp", help="run the Lockstep MCP server on stdio")
    p.set_defaults(fn=cmd_mcp)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
