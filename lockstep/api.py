"""Lockstep operations as plain functions returning JSON-ready data.

The CLI prints these; the MCP server returns them to agents.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

from . import graph as G
from .catalog import STORE_DIR
from .stack import Component, Stack


def default_until() -> dt.date:
    today = dt.date.today()
    try:
        return today.replace(year=today.year + 1)
    except ValueError:  # 29 February
        return today + dt.timedelta(days=365)


def parse_target(t: str) -> tuple[str, str]:
    for sep in ("==", "=", "@"):
        if sep in t:
            p, v = t.split(sep, 1)
            return p.strip().lower(), v.strip()
    if "-" in t:
        p, v = t.rsplit("-", 1)
        return p.lower(), v
    raise ValueError(f"target must look like django=5.2 (got {t!r})")


def _clean(o):
    """Relate temporal values -> ISO strings, recursively."""
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, (dt.date, dt.datetime)):
        return o.isoformat()
    if hasattr(o, "to_native"):
        return _clean(o.to_native())
    return o


def _unknown(values) -> dict[str, Component]:
    out = {}
    for v in values or []:
        p, cycle, provided = (v.split("=") + ["self"])[:3]
        out[p] = Component(cycle, provided or "self")
    return out


def load_stack(conn, name: str) -> Stack:
    rows = G.rows(conn, """
        MATCH (s:Stack {name: $name})-[u:USES]->(r:Release)
        RETURN s.description AS description, s.source AS source, s.unknown AS unknown, r.product AS product,
               r.cycle AS cycle, u.provided_by AS provided_by""", {"name": name})
    if not rows:
        names = [r["name"] for r in G.rows(conn, "MATCH (s:Stack) RETURN s.name AS name ORDER BY name")]
        if name in names:
            raise LookupError(f"stack {name!r} has no components the graph covers, so there is nothing to plan. "
                              "Scan again and read its notes, or add versions in a lockstep.yml.")
        raise LookupError(f"no stack named {name!r} in the store. Stacks: {', '.join(names) or 'none'}")
    comps = {r["product"]: Component(r["cycle"], r["provided_by"] or "self") for r in rows}
    return Stack(name=name, components=comps, description=rows[0]["description"] or "", source=rows[0]["source"] or "",
                 unknown=_unknown(rows[0]["unknown"]))


# --------------------------------------------------------------------------

def stacks(store: Path | str = STORE_DIR) -> list[dict]:
    with G.open_store(store, read_only=True) as conn:
        return _clean(G.rows(conn, """
            MATCH (s:Stack)
            OPTIONAL MATCH (s)-[:USES]->(r:Release)
            WITH s, count(r) AS components
            OPTIONAL MATCH (s)<-[:FOR]-(p:Plan)
            RETURN s.name AS name, s.description AS description, components, p.steps AS plan_steps
            ORDER BY name"""))


def status(stack: str, on: dt.date | None = None, store: Path | str = STORE_DIR) -> dict:
    on = on or dt.date.today()
    with G.open_store(store, read_only=True) as conn:
        st = load_stack(conn, stack)
        comps = G.rows(conn, G.STATUS, {"stack": stack, "on": on.isoformat()})
        pairs = G.rows(conn, G.CONFLICTS, {"stack": stack})
    unknown = [{"product": p, "cycle": c.cycle,
                "note": "outside the graph's release lines, so nothing it requires is checked; a plan moves it into the "
                        "graph first (an UNVERIFIED step)"} for p, c in sorted(st.unknown.items())]
    return _clean({"stack": stack, "on": on, "components": comps, "unverified_pairs": pairs, "outside_graph": unknown})


def why(stack: str, target: str, store: Path | str = STORE_DIR) -> dict:
    product, cycle = parse_target(target)
    name = f"{product}-{cycle}"
    with G.open_store(store, read_only=True) as conn:
        load_stack(conn, stack)
        if not G.rows(conn, "MATCH (r:Release {name: $n}) RETURN r.name AS n", {"n": name}):
            cycles = [r["c"] for r in G.rows(conn, "MATCH (r:Release {product: $p}) RETURN r.cycle AS c ORDER BY r.released", {"p": product})]
            raise LookupError(f"no release {name} in the graph. {product} releases: {', '.join(cycles) or 'none (not in the catalog)'}")
        constraints = G.rows(conn, G.WHY, {"stack": stack, "target": name})
        os_routes = {}
        for c in constraints:
            if not c["satisfied"] and c["provided_by"] == "os":
                os_routes[c["product"]] = G.rows(conn, G.WHY_OS, {"stack": stack, "target": name, "product": c["product"]})
        dependents = G.rows(conn, G.DEPENDENTS, {"stack": stack, "product": product, "candidate": name})
        shipped_by = G.rows(conn, G.SHIPPED_BY, {"stack": stack, "target": name})
    blocked = (any(not c["satisfied"] for c in constraints) or any(not d["still_ok"] for d in dependents)
               or (bool(shipped_by) and not any(r["current_os"] for r in shipped_by)))
    return _clean({"stack": stack, "target": name, "blocked": blocked, "constraints": constraints,
                   "os_routes": os_routes, "dependents": dependents, "shipped_by": shipped_by})


def goal_text(plan) -> str:
    goal = f"nothing past end of life on {plan.until.isoformat()}, no deprecated packages"
    if plan.targets:
        goal += ", " + ", ".join(f"{p} {v}+" for p, v in plan.targets.items())
    return goal


def _save_plan(conn, plan) -> str:
    name = f"{plan.stack}-plan"
    steps = []
    for s in plan.steps:
        body = "\n".join(["Why now:"] + [f"- {w}" for w in s.why] + ["", "Declared compatible:"] + [f"- {w}" for w in s.safe])
        steps.append({"n": s.n, "action": s.action, "summary": s.summary, "why": " ".join(s.why), "body": body,
                      "track": s.track, "lockstep": s.n_primary < len(s.moves), "untested": bool(s.untested),
                      "breaking": [f"{b['release']}: {b['note']} ({b['source']})" for b in s.breaking],
                      "unverified": bool(s.unverified or s.unchecked),
                      "moves": [{"from": a, "to": b, "lockstep": i >= s.n_primary} for i, (a, b) in enumerate(s.moves)]})
    conn.execute(G.SAVE_PLAN, {"stack": plan.stack, "name": name, "created": dt.date.today().isoformat(),
                               "goal": goal_text(plan), "until": plan.until.isoformat(), "steps": steps})
    froms = [{"step": f"{name}-{s.n}", "release": a} for s in plan.steps for a, _ in s.moves]
    conn.execute(G.LINK_STEP_FROM, {"froms": froms})
    links = [{"step": f"{name}-{s.n}", "release": b["release"], "reason": b["reason"], "source": b["source"]}
             for s in plan.steps for b in s.because]
    if links:
        conn.execute(G.LINK_STEP_REASONS, {"links": links})
    pairs = [{"a": f"{name}-{a.n}", "b": f"{name}-{b.n}"} for a, b in zip(plan.steps, plan.steps[1:])]
    if pairs:
        conn.execute(G.LINK_STEP_ORDER, {"pairs": pairs})
    return name


def plan_object(conn, stack: Stack, until: dt.date, targets: dict[str, str], jump: bool = False):
    from .planner import make_plan
    return make_plan(conn, stack, until, targets, step_releases=not jump)


def plan(stack: str, until: dt.date | None = None, targets: list[str] | dict | None = None,
         save: bool = False, store: Path | str = STORE_DIR, jump: bool = False) -> dict:
    until = until or default_until()
    if isinstance(targets, dict):
        tdict = {k.lower(): str(v) for k, v in targets.items()}
    else:
        tdict = dict(parse_target(t) for t in (targets or []))
    with G.open_store(store, read_only=not save) as conn:
        st = load_stack(conn, stack)
        p = plan_object(conn, st, until, tdict, jump)
        saved = _save_plan(conn, p) if save and p.steps else None
    return {
        "stack": p.stack, "goal": goal_text(p), "until": p.until.isoformat(), "start": p.start, "end": p.end,
        "problems": p.problems, "notes": p.notes, "saved_as": saved,
        "steps": [{"n": s.n, "track": s.track, "action": s.action, "summary": s.summary,
                   "lockstep": s.n_primary < len(s.moves), "untested": [list(x) for x in s.untested],
                   "breaking": s.breaking, "unverified": s.unverified + s.unchecked,
                   "moves": [{"from": a, "to": b} for a, b in s.moves], "why": s.why, "safe": s.safe,
                   "because": s.because} for s in p.steps],
    }


def traps(store: Path | str = STORE_DIR) -> list[dict]:
    with G.open_store(store, read_only=True) as conn:
        return _clean(G.rows(conn, G.TRAPS))


def steps(stack: str, store: Path | str = STORE_DIR) -> list[dict]:
    with G.open_store(store, read_only=True) as conn:
        return _clean(G.rows(conn, G.PLAN_STEPS, {"stack": stack}))


def done(stack: str, n: int, store: Path | str = STORE_DIR, force: bool = False) -> dict:
    """Mark step n done and move the stack to its releases. Refuses out-of-order steps unless forced."""
    with G.open_store(store) as conn:
        steps_ = G.rows(conn, G.PLAN_STEPS, {"stack": stack})
        step = next((s for s in steps_ if s["n"] == n), None)
        if step is None:
            raise LookupError(f"no step {n} in the saved plan for {stack}")
        if step["status"] == "done":
            return {"step": {"step": f"{stack}-plan-{n}", "summary": step["summary"], "status": "done"},
                    "moved": [], "already_done": True}
        if not force:
            pending = [s["n"] for s in steps_ if s["n"] < n and s["status"] != "done" and s["track"] == step["track"]]
            if pending:
                which = f"step {pending[0]} comes" if len(pending) == 1 else f"steps {', '.join(map(str, pending))} come"
                raise ValueError(f"{which} first in the {step['track']} track; do {'it' if len(pending) == 1 else 'them'} "
                                 "first, or pass --force")
            uses = {r["r"] for r in G.rows(conn, "MATCH (:Stack {name: $s})-[:USES]->(r:Release) RETURN r.name AS r", {"s": stack})}
            missing = [f for f in step["from_releases"] if f not in uses]
            if missing:
                raise ValueError(f"the stack no longer uses {', '.join(missing)}, which step {n} upgrades from; "
                                 "re-plan, or pass --force")
        marked = G.rows(conn, G.MARK_STEP, {"stack": stack, "n": n, "status": "done",
                                            "today": dt.date.today().isoformat()})
        moved = G.rows(conn, G.APPLY_STEP, {"stack": stack, "n": n})
        if step.get("unverified"):
            # the entry step: the stack starts using the entry release, and the version outside the graph is gone
            st = load_stack(conn, stack)
            for to in step["to_releases"]:
                product = to.rsplit("-", 1)[0]
                comp = st.unknown.pop(product, None)
                if comp is not None:
                    conn.execute("MATCH (s:Stack {name: $s}), (t:Release {name: $t}) "
                                 "CREATE (s)-[:USES {provided_by: $pb}]->(t)", {"s": stack, "t": to, "pb": comp.provided_by})
                    moved.append({"old": f"{product}-{comp.cycle}", "new": to})
            conn.execute("MATCH (s:Stack {name: $s}) SET s.unknown = $u",
                         {"s": stack, "u": [f"{p}={c.cycle}={c.provided_by}" for p, c in sorted(st.unknown.items())]})
    return {"step": marked[0], "moved": moved, "already_done": False}


def scan(target: str, name: str | None = None, save: bool = False, store: Path | str = STORE_DIR) -> dict:
    from .scan import scan_project
    st = scan_project(target, name=name)
    if save and not st.components and not st.unknown:
        st.notes.append("nothing the graph covers was found, so the stack was not saved")
        save = False
    if save:
        with G.open_store(store) as conn:
            G.save_stack(conn, st)
    return {"name": st.name, "source": st.source, "saved": save,
            "components": {p: {"cycle": c.cycle, "provided_by": c.provided_by} for p, c in st.components.items()},
            "outside_graph": {p: {"cycle": c.cycle, "provided_by": c.provided_by} for p, c in st.unknown.items()},
            "notes": st.notes}


def cypher(query: str, params: dict | None = None, store: Path | str = STORE_DIR, write: bool = False) -> list[dict]:
    with G.open_store(store, read_only=not write) as conn:
        return _clean(G.rows(conn, query, params or {}))
