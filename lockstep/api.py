"""Lockstep operations as plain functions returning JSON-ready data.

The CLI prints these; the MCP server returns them to agents.
"""
from __future__ import annotations

import datetime as dt
import re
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
        RETURN s.description AS description, s.source AS source, s.unknown AS unknown, s.pins AS pins, s.dev AS dev, s.lock_only AS lock_only,
               s.npm_locked AS npm_locked, s.settings AS settings, s.assumed AS assumed,
               r.product AS product,
               r.cycle AS cycle, u.provided_by AS provided_by""", {"name": name})
    if not rows:
        # every version older than the graph covers (gothinkster/django-realworld-example-app, 2017: Django 1.10, DRF
        # 3.4): no USES edge, but the stack is there, and the planner's entry steps move each version into the graph
        rows = [dict(r, product=None) for r in G.rows(conn, """
            MATCH (s:Stack {name: $name}) WHERE size(coalesce(s.unknown, [])) > 0
            RETURN s.description AS description, s.source AS source, s.unknown AS unknown, s.pins AS pins, s.dev AS dev,
                   s.lock_only AS lock_only, s.npm_locked AS npm_locked, s.settings AS settings,
                   s.assumed AS assumed""", {"name": name})]
    if not rows:
        names = [r["name"] for r in G.rows(conn, "MATCH (s:Stack) RETURN s.name AS name ORDER BY name")]
        if name in names:
            raise LookupError(f"stack {name!r} has no components the graph covers, so there is nothing to plan. "
                              "Scan again and read its notes, or add versions in a lockstep.yml.")
        raise LookupError(f"no stack named {name!r} in the store. Stacks: {', '.join(names) or 'none'}")
    comps = {r["product"]: Component(r["cycle"], r["provided_by"] or "self") for r in rows if r["product"]}
    from .stack import pins_dict
    return Stack(name=name, components=comps, description=rows[0]["description"] or "", source=rows[0]["source"] or "",
                 unknown=_unknown(rows[0]["unknown"]), pins=pins_dict(rows[0]["pins"]), dev=list(rows[0].get("dev") or []),
                 lock_only=list(rows[0].get("lock_only") or []), npm_locked=list(rows[0].get("npm_locked") or []),
                 settings=list(rows[0].get("settings") or []), assumed=list(rows[0].get("assumed") or []))


# --------------------------------------------------------------------------

def data_date(store: Path | str = STORE_DIR) -> str | None:
    """The newest release date in the graph: how far its data runs (the store records no build date)."""
    with G.open_store(store, read_only=True) as conn:
        rows = G.rows(conn, "MATCH (r:Release) WHERE r.released IS NOT NULL RETURN max(r.released) AS m")
    return str(rows[0]["m"]) if rows and rows[0]["m"] else None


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
        st = load_stack(conn, stack)
        if not G.rows(conn, "MATCH (r:Release {name: $n}) RETURN r.name AS n", {"n": name}):
            cycles = [r["c"] for r in G.rows(conn, "MATCH (r:Release {product: $p}) RETURN r.cycle AS c ORDER BY r.released", {"p": product})]
            raise LookupError(f"no release {name} in the graph. {product} releases: {', '.join(cycles) or 'none (not in the catalog)'}")
        constraints = G.rows(conn, G.WHY, {"stack": stack, "target": name})
        os_routes = {}
        for c in constraints:
            if not c["satisfied"] and c["provided_by"] == "os":
                os_routes[c["product"]] = G.rows(conn, G.WHY_OS, {"stack": stack, "target": name, "product": c["product"]})
        dependents = G.rows(conn, G.DEPENDENTS, {"stack": stack, "product": product, "candidate": name})
        # still_ok is the release line's claim, made by its newest patch: say so when the project pins an older one
        # (Flask-RESTful 0.3 runs with Flask 2.0 at 0.3.10; the pinned 0.3.7 doesn't)
        from .pins import _pin_version, _stale_patch
        for d in dependents:
            latest = (G.rows(conn, "MATCH (r:Release {name: $n}) RETURN r.latest AS l", {"n": d["release"]}) or [{}])[0].get("l")
            pin = st.pins.get(d["product"])
            if d["still_ok"] and pin and _stale_patch(pin, latest):
                d["at_patch"] = latest
                d["note"] = (f"the {d['cycle']} line runs with it at {latest}, its newest patch; you pin "
                             f"{_pin_version(pin)}: raise it to {latest} with this move")
        shipped_by = G.rows(conn, G.SHIPPED_BY, {"stack": stack, "target": name})
    blocked = (any(not c["satisfied"] for c in constraints) or any(not d["still_ok"] for d in dependents)
               or (bool(shipped_by) and not any(r["current_os"] for r in shipped_by)))
    return _clean({"stack": stack, "target": name, "blocked": blocked, "constraints": constraints,
                   "os_routes": os_routes, "dependents": dependents, "shipped_by": shipped_by})


def prove(stack: str, store: Path | str = STORE_DIR) -> dict:
    """Relate proves each saved step: the stack after the step is rebuilt from the Step nodes' MOVES, and one Cypher
    query (G.PROVE_STEP) checks every REQUIRES edge between its releases against a COMPATIBLE_WITH edge, or the pair
    already running together today. An UNDECLARED edge holds only if the step that brings it is flagged TEST; anything
    else is unmet. The planner (Python) chose the order; this checks it, in the graph, without the planner."""
    import time
    with G.open_store(store, read_only=True) as conn:
        load_stack(conn, stack)
        steps = G.rows(conn, G.PLAN_STEPS, {"stack": stack})
        if not steps:
            raise LookupError(f"no saved plan for {stack}: run lockstep plan {stack} --save")
        moves = G.rows(conn, G.PLAN_MOVES, {"stack": stack})
        today = {r["product"]: r["release"] for r in G.rows(conn, G.STACK_RELEASES, {"stack": stack})}
        by_step: dict[int, list[dict]] = {}
        for m in moves:
            by_step.setdefault(m["n"], []).append(m)
        # steps already marked done have moved the stack's USES edges: undo them, newest first, for the start
        for st in sorted((s for s in steps if s["status"] == "done"), key=lambda s: -s["n"]):
            for m in by_step.get(st["n"], []):
                if today.get(m["to_product"]) == m["to_release"]:
                    del today[m["to_product"]]
                if m["from_product"]:
                    today[m["from_product"]] = m["from_release"]
        state, out, flagged = dict(today), [], set()
        t0 = time.perf_counter()
        for st in steps:
            for m in by_step.get(st["n"], []):
                if m["from_product"] and m["from_product"] != m["to_product"]:
                    state.pop(m["from_product"], None)  # replaced by another package (node-sass -> sass)
                state[m["to_product"]] = m["to_release"]
            for e in st.get("edits") or []:
                if e.startswith("remove "):
                    state.pop(e.split(" ", 1)[1].strip(), None)  # a replace-or-remove step
            t1 = time.perf_counter()
            rows = G.rows(conn, G.PROVE_STEP, {"state": sorted(state.values()), "today": sorted(today.values())})
            ms = (time.perf_counter() - t1) * 1000
            unmet, undeclared = [], 0
            for r in rows:
                pair = (r["release"], r["requires"])
                if r["verdict"] == "undeclared" and (pair in flagged or st.get("untested")):
                    flagged.add(pair)
                    undeclared += 1
                elif r["verdict"] in ("undeclared", "unmet"):
                    unmet.append({"release": r["release"], "requires": r["requires"], "spec": r["spec"],
                                  "why": "UNDECLARED edge, and the step isn't flagged TEST" if r["verdict"] == "undeclared"
                                  else "no COMPATIBLE_WITH edge, and the pair doesn't run together today"})
            out.append({"n": st["n"], "summary": st["summary"], "edges": len(rows),
                        "met": sum(r["verdict"] == "met" for r in rows),
                        "runs_today": sum(r["verdict"] == "runs today" for r in rows),
                        "undeclared_flagged": undeclared, "unmet": unmet, "ms": round(ms, 1),
                        "evidence": sorted({r["evidence"] for r in rows if r["evidence"]})})
    return {"stack": stack, "plan": steps[0]["plan"], "holds": not any(s["unmet"] for s in out), "steps": out,
            "edges": sum(s["edges"] for s in out), "ms": round((time.perf_counter() - t0) * 1000, 1),
            "query": G.PROVE_STEP.strip()}


def behind(conn, plan) -> list[dict]:
    """Components the plan leaves on an older major than the newest in the graph. The goal asks only for nothing past
    end of life, so a React 16 with no end-of-life date meets it: say what stays behind instead of "goal met"."""
    state = dict(plan.end or plan.start or {})
    if not state:
        return []
    from packaging.version import InvalidVersion, Version
    from .catalog import product_index
    rows = G.rows(conn, "MATCH (r:Release) WHERE r.product IN $ps RETURN r.product AS p, r.name AS name, r.cycle AS cycle, "
                        "r.eol AS eol",
                  {"ps": sorted(state)})
    by_p: dict = {}
    for r in rows:
        by_p.setdefault(r["p"], []).append(r)
    out = []
    major = lambda c: int(c.split(".")[0]) if c and c.split(".")[0].isdigit() else None
    for p, rel in sorted(state.items()):
        def key(r):
            try:
                return (0, Version(r["cycle"]))
            except InvalidVersion:
                return (1, Version("0"))
        rs = sorted(by_p.get(p, []), key=key)
        cur = next((r for r in rs if r["name"] == rel), None)
        if not rs or cur is None or product_index().get(p, {}).get("kind") in ("os", "runtime", "database"):
            continue
        a, b = major(cur["cycle"]), major(rs[-1]["cycle"])
        if a is None or b is None or b <= a or b >= 1000:  # calendar versions (pytz 2016 -> 2026) aren't majors
            continue
        out.append({"product": p, "title": product_index().get(p, {}).get("title") or p, "cycle": cur["cycle"],
                    "newest": rs[-1]["cycle"], "eol": str(cur["eol"]) if cur.get("eol") else None})
    return out


def behind_note(stack: str, left: list[dict]) -> str:
    """The plan's last word on what it leaves on an older major."""
    undated = [b for b in left if not b["eol"]]
    dated = [b for b in left if b["eol"]]
    parts = []
    if undated:
        parts.append(", ".join(f"{b['title']} {b['cycle']} → {b['newest']}" for b in undated)
                     + (" have" if len(undated) > 1 else " has") + " no end-of-life date in the graph")
    if dated:
        parts.append(", ".join(f"{b['title']} {b['cycle']} (until {b['eol']}; {b['newest']} is newer)" for b in dated)
                     + (" are" if len(dated) > 1 else " is") + " supported past your goal date")
    return ("Not planned: newer majors. The goal asks only that nothing is past end of life: " + "; ".join(parts)
            + ". Moving to them is a decision of its own: lockstep plan " + stack + " "
            + " ".join(f"--target {b['product']}={b['newest']}" for b in left[:2]))


def _outside_majors(bumps: list[dict]) -> list[dict]:
    """Raises of pins outside the graph that cross a major version (marshmallow 2 -> 3, swag-client 0.4 -> 3.0): flagged
    MAJOR like the graph's own moves, since there are no migration notes for them here."""
    out = []
    for b in bumps:
        m = re.search(r"(?:===?|>=|~=|>)\s*([\d][\w.]*)", str(b.get("to") or ""))  # the raise's floor (vine<6,>=5 -> 5)
        to = m.group(1) if m else ""
        try:
            a, z = int(str(b.get("from") or "").split(".")[0]), int(to.split(".")[0])
        except ValueError:
            continue
        if z > a:
            out.append({"release": f"{b['package']} {to}", "from": b.get("from"), "majors": list(range(a + 1, z + 1)),
                        "outside": True})
    return out


def goal_text(plan) -> str:
    goal = f"nothing past end of life on {plan.until.isoformat()}, no deprecated packages"
    if plan.targets:
        goal += ", " + ", ".join(f"{p} {v}+" for p, v in plan.targets.items())
    return goal


def _resolver_text(r: dict) -> str:
    if r["status"] == "blocked":
        return f"BLOCKED: uv can't resolve this step ({', '.join(r['conflict'])}): {r['detail']}"
    if r["status"] == "ok":
        return ("uv finds a version for every pin (resolution only: nothing installed or imported)"
                + (f" (left out: {', '.join(r['left_out'])})" if r["left_out"] else ""))
    if r["status"] == "skipped":
        return f"not run: {r['detail']}"
    return f"not checked by the resolver: {r['detail']}"


# django-crispy-forms 2.0 moved its Bootstrap template packs into packages of their own (its 2.0a1 changelog): the
# package for each CRISPY_TEMPLATE_PACK it used to ship
CRISPY_PACKS = {"bootstrap": "crispy-forms-bootstrap2", "bootstrap3": "crispy-bootstrap3", "bootstrap4": "crispy-bootstrap4"}
CRISPY_SOURCE = "https://github.com/django-crispy-forms/django-crispy-forms/blob/main/CHANGELOG.md#20a1-2023-01-18"


def also_lines(st: Stack, moves) -> list[str]:
    """What a step needs beyond its pins, from the project's settings: vitorfs/colossus sets CRISPY_TEMPLATE_PACK to
    bootstrap4, and moving django-crispy-forms to 2.0 without crispy-bootstrap4 fails every form render."""
    pack = dict(x.split("=", 1) for x in getattr(st, "settings", []) or [] if "=" in x).get("CRISPY_TEMPLATE_PACK")
    pkg = CRISPY_PACKS.get(pack or "")
    if not pkg or pkg in st.pins:
        return []
    major = lambda r: int(re.match(r"\d+", r.rsplit("-", 1)[1]).group(0)) if re.match(r"\d+", r.rsplit("-", 1)[1]) else 0
    for a, b in moves:
        if a.startswith("django-crispy-forms-") and b.startswith("django-crispy-forms-") and major(a) < 2 <= major(b):
            return [f"add {pkg} to your requirements and \"{pkg.replace('-', '_')}\" to INSTALLED_APPS: crispy-forms 2.0 "
                    f"moved the {pack} template pack (your CRISPY_TEMPLATE_PACK) into it ({CRISPY_SOURCE})"]
    return []


def _save_plan(conn, plan, checks: dict | None = None) -> str:
    name = f"{plan.stack}-plan"
    steps = []
    checks = checks or {"steps": {}}
    for s in plan.steps:
        c = checks["steps"].get(s.n) or {}
        r = c.get("resolver") or {"status": "unchecked", "detail": "not run", "conflict": [], "left_out": []}
        body = "\n".join((["Pin:"] + [f"- {x}" for x in c["edits"]] + [""] if c.get("edits") else [])
                         + (["Also:"] + [f"- {x}" for x in s.also] + [""] if getattr(s, "also", None) else [])
                         + ["Why now:"] + [f"- {w}" for w in s.why] + ["", "Declared compatible:"] + [f"- {w}" for w in s.safe]
                         + (["", "Raises pins outside the graph:"] + [f"- {b['text']}" for b in c["bumps"]] if c.get("bumps") else [])
                         + (["", "Test (pins outside the graph, or set aside):"] + [f"- {t['text']}" for t in c["outside_test"]] if c.get("outside_test") else [])
                         + (["", "Not checked (pins outside the graph):"] + [f"- {u}" for u in c["unchecked"]] if c.get("unchecked") else [])
                         + ["", "Resolver:", f"- {_resolver_text(r)}"])
        steps.append({"n": s.n, "action": s.action, "summary": s.summary, "why": " ".join(s.why), "body": body,
                      "track": s.track, "lockstep": s.n_primary < len(s.moves), "untested": bool(s.untested),
                      "breaking": [f"{b['release']}: {b['note']} ({b['source']})" for b in s.breaking],
                      "unverified": bool(s.unverified or s.unchecked),
                      "major": [x["release"] for x in s.major],
                      "edits": c.get("edits", []),
                      "bumps": [b["text"] for b in c.get("bumps", [])],
                      "outside_test": [t["text"] for t in c.get("outside_test", [])],
                      "unchecked_pins": c.get("unchecked", []),
                      "resolver": r["status"], "resolver_detail": _resolver_text(r),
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


def plan_object(conn, stack: Stack, until: dt.date, targets: dict[str, str], jump: bool = False,
                budget: float | None = None, retry: float | None = None):
    """Plan within a time budget (default 30 s). A plan that fell back (the search ran out, or only the spine was
    planned) is searched for again once with `retry` seconds, when given: TabbycatDebate/tabbycat's 30 s search fell
    back to moving Django alone (verify: 0 of 12), and a 180 s one found the DRF 3.15 and Channels 3.0 bridge plan."""
    from .planner import PLAN_SECONDS
    budget = float(budget or PLAN_SECONDS)
    p = _plan_object(conn, stack, until, targets, jump, budget)
    p.budget_used = budget
    if getattr(p, "fell_back", False) and retry and retry > budget:
        again = _plan_object(conn, stack, until, targets, jump, float(retry))
        if not getattr(again, "fell_back", False) and not again.problems:
            again.notes.insert(0, f"The {budget:.0f} s search ran out and fell back to a partial plan, so the search ran "
                                  f"again for up to {retry:.0f} s: this plan is from that search.")
            again.budget_used = float(retry)
            return again
        p.retried = float(retry)
    return p


def _plan_object(conn, stack: Stack, until: dt.date, targets: dict[str, str], jump: bool, budget: float):
    """Plan within a time budget (the set-aside fallback included). Past it: the best plan found so far, a note saying
    which part was cut short, and the command for a longer search."""
    from . import clock
    from .planner import make_plan
    t0 = clock.now()  # the work clock (lockstep/clock.py): the same stack gets the same plan under any load
    full, dev = stack, [p for p in (stack.dev or []) if p in stack.components or p in stack.unknown]
    if dev:  # development-only requirements don't run in production: plan the rest, then say what fits its end state
        stack = Stack(name=stack.name, components={p: c for p, c in stack.components.items() if p not in dev},
                      description=stack.description, source=stack.source,
                      unknown={p: c for p, c in stack.unknown.items() if p not in dev}, pins=dict(stack.pins),
                      dev=list(stack.dev), lock_only=list(stack.lock_only), npm_locked=list(stack.npm_locked))
    p = make_plan(conn, stack, until, targets, step_releases=not jump, seconds=budget)
    cut = ["the search for an order of deploys"] if p.out_of_time else []
    if p.struggled:  # out of budget, or the last resort: try setting a few plugins aside (lockstep/aside.py)
        from .aside import plan_with_set_aside
        better = plan_with_set_aside(conn, stack, until, targets, not jump, p, deadline=t0 + budget)
        if getattr(p, "aside_cut", False):
            cut.append("setting plugins aside")
        elif better is not p and better.out_of_time:
            cut.append("planning the rest once plugins were set aside")
        p = better
    aimed_note, defaulted = None, {}
    if (getattr(p, "flags", (False, False))[1] or p.problems) and getattr(p, "planner", None):
        # the last resort (or no plan) left a framework on an old line: aim it at its newest line and search again
        # (cosmic-byte/flask-restplus-boilerplate: Flask 0.12 stayed put on Python 3.12; aimed at 3.1, a strict plan
        # moves the extensions first, then Flask with Werkzeug, Jinja2, itsdangerous and click)
        from .catalog import product_index
        pl = p.planner
        behind = {q: pl.sub.by_product[q][-1].rsplit("-", 1)[1] for q, c in stack.components.items()
                  if product_index().get(q, {}).get("kind") == "framework" and not pl.stepwise(q)
                  and pl.sub.by_product.get(q) and f"{q}-{c.cycle}" != pl.sub.by_product[q][-1] and q not in targets}
        if behind:
            aimed = make_plan(conn, stack, until, {**targets, **behind}, step_releases=not jump,
                              seconds=budget)  # a budget of its own: it runs only after the last resort
            if not getattr(aimed, "flags", (False, True))[1] and (not aimed.problems or getattr(aimed, "blockers", None)):
                aimed_note = ("No strict order fit the budget for the stack as it is, so the plan aims "
                              + ", ".join(f"{pl.rel(pl.sub.by_product[q][-1])['title']} at {v}" for q, v in behind.items())
                              + ", its newest line (Pallets fixes only the latest feature line), and the search finds "
                              "an order without the last resort.")
                before_aim, p, targets = p, aimed, {**targets, **behind}
                defaulted = {pl.rel(pl.sub.by_product[q][-1])["title"]: v for q, v in behind.items()}
    if p.problems and getattr(p, "blockers", None) and getattr(p, "planner", None):
        # a package with no release for a line the goal needs (Flask-Script and Flask 2): plan without it, and give it
        # one "replace or remove it first" deploy before the step that needs it gone
        old = p.planner
        gone = sorted({old.product(a) for a, _, _ in p.blockers})
        rest = Stack(name=stack.name, components={q: c for q, c in stack.components.items() if q not in gone},
                     description=stack.description, source=stack.source, unknown=dict(stack.unknown),
                     pins=dict(stack.pins), dev=list(stack.dev), lock_only=list(stack.lock_only),
                     npm_locked=list(stack.npm_locked))
        p2 = make_plan(conn, rest, until, targets, step_releases=not jump,
                       seconds=budget if aimed_note else max(5.0, budget - (clock.now() - t0)))
        if p2.problems and any("ran out of budget" in x for x in p2.problems):
            # without the blocker the stack still outgrows the search (hack4impact/flask-base): plan its spine first
            from .aside import plan_spine
            p2 = plan_spine(conn, rest, until, targets, not jump) or p2
        if not p2.problems and getattr(p2, "planner", None):
            # one deploy per package, before the first step that needs it gone, with every reason: Flask-Script is
            # blocked by Flask 2.0 and by Flask-Migrate 3.0 (privacyidea v3.3 got two "replace or remove" deploys)
            removals: dict[str, tuple] = {}
            for a, q, spec in p.blockers:
                ok = lambda r: (a, r) in old.sub.compat or (a, r) in old.sub.undeclared
                n = next((i for i, st in enumerate(p2.states[1:], 1) if q in st and not ok(st[q])), 1)
                why_text = spec.split(" (", 1)[1].rstrip(")") if " (" in spec else spec
                pkg = old.product(a)
                was = removals.get(pkg, (n, pkg, f"Replace or remove {old.title(a)} first", []))
                line = f"{old.title(a)} can't move past {spec.split(' (')[0]}: {why_text}."
                removals[pkg] = (min(n, was[0]), pkg, was[2], was[3] + ([line] if line not in was[3] else []))
            p2.planner.insert_removals(p2, [(n, pkg, what, why + [
                "Replace it, or remove it, in its own deploy; the steps after this one are planned and checked without it."])
                for n, pkg, what, why in removals.values()])
            p = p2
    if p.problems and any("ran out of budget" in x for x in p.problems):
        # no order of deploys at all: plan the runtime-and-framework spine first, set the rest aside (lockstep/aside.py)
        from .aside import plan_spine
        spine = plan_spine(conn, stack, until, targets, not jump)
        if spine is not None:
            p, cut = spine, []
            p.fell_back = True
    if any(getattr(x, "wall_cut", False) for x in (p,)):
        p.notes.append("A search stopped on the wall-clock guard (this machine is much slower than the one the budgets "
                       "were measured on), so this plan may differ on a faster machine.")
    if cut:
        p.fell_back = True
        what = cut[0] + " was" if len(cut) == 1 else ", ".join(cut[:-1]) + " and " + cut[-1] + " were"
        p.notes.append(f"Planning stopped at its {budget:.0f} s budget: {what} cut short, so this is the best plan found "
                       f"in that time. A longer search may find a fuller plan, or the same one: lockstep plan {stack.name} --budget "
                       f"{max(180, int(budget * 4))}")
    if aimed_note and not p.problems:
        p.notes.insert(0, aimed_note)
        default_goal_why(p, defaulted)
    elif aimed_note:  # aiming made it worse (a blocker it couldn't plan around): the last-resort plan stands
        p = before_aim
    if full.dev:
        from .aside import dev_note
        p.dev = list(full.dev)  # their pins stay out of the per-step checks too
        p.notes.append(dev_note(conn, full, p, dev) if dev else
                       f"Left out of the per-step checks as development-only: {', '.join(full.dev)}.")
    return p


def default_goal_why(p, defaulted: dict[str, str]) -> None:
    """The reason at a step that reaches a framework line the plan aimed at (searx/searx@v1.0.0: "You asked for Flask
    3.1 or later", when no one had): a default goal, and why. {title: line}."""
    from .planner import ASKED
    swap = {ASKED.format(title=t, v=v): f"{t} {v} or later is a default goal, not one you asked for: no strict order "
            f"fit the stack as it is, so the plan aims {t} at its newest line." for t, v in defaulted.items()}
    for s in p.steps:
        s.why = [swap.get(w, w) for w in s.why]


def checked_plan(conn, p, st: Stack, resolver: bool = True, metadata: bool = True, progress=None,
                 floors: list[dict] | None = None) -> dict:
    """The per-step checks (lockstep/pins.py), with what they find fixed in the plan: a pin outside the graph that
    alone keeps a step from installing is raised in that step if some release of it installs, or else gets one
    "replace or remove it first" deploy before the step, and the plan is checked again without it.

    floors: raises lockstep verify found by installing (flask-whooshee 0.7.0 doesn't import with Flask-SQLAlchemy 3.1;
    0.9.1 does), each applied at the first step that moves to the releases it was found at."""
    from .pins import check_plan
    planner = getattr(p, "planner", None)
    caps = [f["cap"] for f in floors or [] if f.get("cap")]
    if caps:  # floating dependencies capped (lockstep verify): as if the project pinned them, from the start
        st = Stack(name=st.name, components=st.components, description=st.description, source=st.source,
                   unknown=st.unknown, pins={**st.pins, **{f["package"]: f["cap"] for f in floors if f.get("cap")}},
                   dev=st.dev, lock_only=st.lock_only, npm_locked=st.npm_locked)
        p.notes.insert(0, "Your current stack fails today because dependencies it doesn't pin moved on; lockstep verify "
                       "found the caps that make it import, and every step keeps them until a step needs newer: add "
                       + ", ".join(caps) + " to your requirements.")
    for f in [f for f in floors or [] if f.get("remove")]:  # no release imports: one deploy replaces or removes it
        step = _floor_step(p, f)
        if step is not None and planner is not None and not any(f["package"] in s.removes for s in p.steps):
            what = f"Replace {f['pin']} with {f['successor']}" if f.get("successor") else f"Replace or remove {f['pin']}"
            planner.insert_removals(p, [(step.n, f["package"], f"{what} first", [
                f"No release of {f['package']} imports with step {step.n + 1} ({f['why']}); lockstep verify installed it "
                "to find out. " + (f"{f['successor']} is its maintained successor (REPLACED_BY in the graph). "
                                   if f.get("successor") else "")
                + "Change the code that uses it in its own deploy; the steps after this one are checked without it."])])
    for f in [f for f in floors or [] if not f.get("remove") and not f.get("cap")]:
        step = _floor_step(p, f)
        if step is not None and f["package"] not in step.raises:
            step.raises[f["package"]] = f["version"]  # None: drop the line (pathtools, once watchdog no longer needs it)
            step.raise_why = {**getattr(step, "raise_why", {}), f["package"]: "verify"}
    checks = check_plan(conn, p, st, resolver=resolver, metadata=metadata, progress=progress)
    for _ in range(8):
        if _reresolve_raises(p, st, checks):  # once the earlier steps' fixes are in, so a step's other pins are final
            checks = check_plan(conn, p, st, resolver=resolver, metadata=metadata, progress=progress)
            continue
        fixes = checks.get("fixes") or []
        if not fixes or planner is None:
            break
        f = fixes[0]
        step = next(s for s in p.steps if s.n == f["n"])
        if f["action"] == "raise":
            step.raises[f["package"]] = f["version"]
            if f.get("why"):
                step.raise_why = {**getattr(step, "raise_why", {}), f["package"]: f["why"]}
        else:
            moves = ", ".join(planner.title(b) for _, b in step.moves) or "this stack"
            planner.insert_removals(p, [(f["n"], f["package"], f"Replace or remove {f['pin']} first", [
                f"No release of {f['package']} installs with step {f['n'] + 1} ({moves})"
                + (f": {f['pin']} requires {f['needs']}" if f.get("needs") else "") + ", and uv finds no newer "
                "release that allows it. Replace it with a maintained package, or remove it, in its own deploy; the "
                "steps after this one are checked without it."])])
        checks = check_plan(conn, p, st, resolver=resolver, metadata=metadata, progress=progress)
    return checks


def _floor_step(p, f: dict):
    """The step a fix verify found applies to: the one that moves to the releases it was found with, else the first by
    which the plan has reached them all (a later round's plan may get there in other steps: the fix still applies)."""
    at = set(f.get("at") or [])
    if not at:
        return None
    exact = next((s for s in p.steps if at <= {b for _, b in s.moves}), None)
    if exact is not None:
        return exact
    reached = set()
    for s in p.steps:
        reached |= {b for _, b in s.moves}
        if at <= reached:
            return s
    return None


def _reresolve_raises(p, st: Stack, checks: dict) -> bool:
    """verify's raises were found with an earlier round's pins. Where one keeps its step from resolving with this plan's
    (Netflix/security_monkey: pyOpenSSL 26.2.0 imported in round 1, but needs cryptography 46+, and this plan moves
    cryptography to 45 at step 1), raise it instead to the newest release above the pin that resolves with the step."""
    from .pins import _pin_version, _req_name, find_uv, resolve
    uv, changed = None, False
    for s in p.steps:
        for pkg, v in list(s.raises.items()):
            c = checks["steps"].get(s.n) or {}
            r = c.get("resolver") or {}
            if v is None or getattr(s, "raise_why", {}).get(pkg) != "verify" or r.get("status") != "blocked" \
                    or not re.search(rf"\b{re.escape(pkg)}==", (r.get("detail") or "").lower()):
                continue
            uv = uv or find_uv()
            if not uv:
                return changed
            was = _pin_version(st.pins.get(pkg) or "")
            lines = [x for x in c["lines"] if _req_name(x) != pkg] + [f"{pkg}>{was}" if was else pkg]
            res = resolve(uv, lines, c["python"], set(r.get("left_out") or []))
            new = (res.get("resolved") or {}).get(pkg) if res["status"] == "ok" else None
            if new and new != v:
                s.raises[pkg] = new
                s.raise_why[pkg] = "verify-resolved"
                s.raise_found = {**getattr(s, "raise_found", {}), pkg: v}
                changed = True
    return changed


def check_notes(p, checks: dict) -> list[str]:
    """One summary of the per-step checks, in place of a blanket "checked"."""
    notes = list(checks["notes"])
    steps = checks["steps"]
    skipped = [s.n for s in p.steps if s.n in steps and steps[s.n]["resolver"]["status"] == "skipped"]
    statuses = [steps[s.n]["resolver"]["status"] for s in p.steps if s.n in steps and s.n not in skipped]
    blocked = [s.n for s in p.steps if s.n in steps and steps[s.n]["resolver"]["status"] == "blocked"]
    if blocked:
        notes.append(f"BLOCKED: uv can't resolve step{'s' if len(blocked) > 1 else ''} {', '.join(map(str, blocked))} "
                     "with your other pins; each says which pin is in the way.")
    elif statuses and all(x == "ok" for x in statuses):
        notes.append("Resolver check (uv pip compile, independent of the graph): at every "
                     + ("step" if not skipped else "Python step") + ", uv finds a version for each pin, for Linux and "
                     "the step's Python. That rules out conflicting pins only: nothing was installed or imported. "
                     f"To install and import each step: lockstep verify {p.stack}")
    elif statuses and all(steps[s.n]["resolver"]["detail"] == "no Python packages" for s in p.steps if s.n in steps):
        pass  # a Node.js app: the resolver check is for Python pins
    elif statuses:
        reasons = sorted({steps[s.n]["resolver"]["detail"] for s in p.steps
                          if s.n in steps and steps[s.n]["resolver"]["status"] == "unchecked"})
        notes.append("The resolver check didn't run on every step: " + "; ".join(reasons) + ".")
    if skipped and statuses:
        npm = any("npm" in steps[n]["resolver"]["detail"] for n in skipped)
        notes.append(f"Step{'s' if len(skipped) > 1 else ''} {', '.join(map(str, skipped))} "
                     f"change{'' if len(skipped) > 1 else 's'} no Python package, so uv has nothing new to resolve there"
                     + ("; the npm packages' peer ranges aren't checked (ESLint against Create React App's, say)" if npm else "")
                     + ".")
    aside = sorted({s.n for s in p.steps if any(t.get("aside") for t in steps.get(s.n, {}).get("outside_test", []))})
    if aside:
        notes.append("Components set aside stay installed as pinned, so each step is checked against them too, by their "
                     f"graph edges: flagged TEST at step{'s' if len(aside) > 1 else ''} {', '.join(map(str, aside))}, "
                     "where one doesn't declare what the step moves to.")
    locked = sorted({s.n for s in p.steps if any(t.get("lock") for t in steps.get(s.n, {}).get("outside_test", []))})
    if locked:
        notes.append("npm packages only your lock file pins aren't planned, but a known Node.js break of theirs is checked: "
                     f"flagged TEST at step{'s' if len(locked) > 1 else ''} {', '.join(map(str, locked))} (-v says which "
                     "and what to update).")
    if checks["outside"]:
        test = sorted({s.n for s in p.steps if any(not t.get("aside") and not t.get("lock")
                                                   for t in steps.get(s.n, {}).get("outside_test", []))})
        silent = sorted({s.n for s in p.steps if steps.get(s.n, {}).get("unchecked")})
        notes.append(f"{len(checks['outside'])} pins are outside the graph. At each step that moves what they plug into, "
                     "their own PyPI metadata is read with the graph's rules, at the version installed there (a pin a "
                     "step raises is read at its new version, against everything that step runs with)"
                     + (f"; flagged TEST at step{'s' if len(test) > 1 else ''} {', '.join(map(str, test))}" if test else "")
                     + (f"; listed as not checked at step{'s' if len(silent) > 1 else ''} {', '.join(map(str, silent))}, "
                        "where they don't say which versions they support" if silent else "") + ".")
    return notes


def plan(stack: str, until: dt.date | None = None, targets: list[str] | dict | None = None,
         save: bool = False, store: Path | str = STORE_DIR, jump: bool = False, check: bool | None = None,
         progress=None, budget: float | None = None, checks_out: bool = False, floors: list[dict] | None = None,
         retry: float | None = None) -> dict:
    """Plan, then check each step against the project's own pins (see lockstep/pins.py; needs uv and PyPI).
    check=None means on, unless LOCKSTEP_CHECK=0 (the test suite runs offline)."""
    import os

    if check is None:
        check = os.environ.get("LOCKSTEP_CHECK", "1") != "0"
    until = until or default_until()
    if isinstance(targets, dict):
        tdict = {k.lower(): str(v) for k, v in targets.items()}
    else:
        tdict = dict(parse_target(t) for t in (targets or []))
    with G.open_store(store, read_only=not save) as conn:
        st = load_stack(conn, stack)
        if progress:
            progress(f"planning {len(st.components)} components")
        p = plan_object(conn, st, until, tdict, jump, budget=budget, retry=retry)
        if progress:
            progress(f"planned {len(p.steps)} steps")
        for s in p.steps:
            s.also = also_lines(st, s.moves)
        checks = checked_plan(conn, p, st, resolver=check, metadata=check, progress=progress, floors=floors) if p.steps else \
            {"steps": {}, "notes": [], "outside": []}
        saved = _save_plan(conn, p, checks) if save and p.steps else None
        left = behind(conn, p) if not p.problems else []
    empty = {"edits": [], "bumps": [], "conflicts": [], "outside_test": [], "unchecked": [],
             "resolver": {"status": "unchecked", "detail": "", "conflict": [], "left_out": []}}
    out = {
        "stack": p.stack, "goal": goal_text(p), "until": p.until.isoformat(), "start": p.start, "end": p.end,
        "problems": p.problems, "saved_as": saved, "behind": left,
        # a partial plan: the search ran out (and, if retried, ran out again); the budget the plan was found with
        "fell_back": bool(getattr(p, "fell_back", False)), "retried": getattr(p, "retried", None),
        "budget_used": getattr(p, "budget_used", None),
        "notes": p.notes + (check_notes(p, checks) if p.steps else []) + ([behind_note(p.stack, left)] if left else []),
        "set_aside": getattr(p, "set_aside", []), "dev": getattr(p, "dev", []), "lock_only": list(st.lock_only),
        # the repo names no Python, so the scan assumed one: said at the top, not only in the scan's notes
        **({"assumed": st.assumed} if st.assumed else {}),
        "steps": [{"n": s.n, "track": s.track, "action": s.action, "summary": s.summary,
                   "lockstep": s.n_primary < len(s.moves), "untested": [list(x) for x in s.untested],
                   # new pairs with a release outside the graph that the graph's requirements rule out (flagged TEST)
                   **({"outside_conflicts": [list(x) for x in s.outside_conflicts]} if s.outside_conflicts else {}),
                   "breaking": s.breaking, "unverified": s.unverified + s.unchecked,
                   "major": s.major + _outside_majors(checks["steps"].get(s.n, empty)["bumps"]),
                   "moves": [{"from": a, "to": b} for a, b in s.moves],
                   "why": s.why + [f"Major version: {m['release'].split(' ')[0]} {m['from']} → {m['release'].split(' ', 1)[1]}, a pin "
                                   "outside the graph raised in this step: no migration notes for it here; read its changelog."
                                   for m in _outside_majors(checks["steps"].get(s.n, empty)["bumps"])], "safe": s.safe,
                   "because": s.because,
                   "edits": checks["steps"].get(s.n, empty).get("edits", []),
                   "also": getattr(s, "also", []),
                   "bumps": checks["steps"].get(s.n, empty)["bumps"],
                   "conflicts": checks["steps"].get(s.n, empty)["conflicts"],
                   "outside_test": checks["steps"].get(s.n, empty)["outside_test"],
                   "unchecked_pins": checks["steps"].get(s.n, empty)["unchecked"],
                   "resolver": checks["steps"].get(s.n, empty)["resolver"]} for s in p.steps],
    }
    caps = [f["cap"] for f in floors or [] if f.get("cap")]
    if caps and out["steps"]:
        # the caps verify found the stack as it is needs (jinja2<3.1): every step is planned and checked with them, so
        # the first step's do: line says to add them, not only a note (a safe step's condition, said where it is acted on)
        out["steps"][0]["caps"] = caps
    if checks_out:
        out["_checks"] = checks
    return out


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


OLDEST_PYTHON_SAID = 4  # Python 3.4: the oldest a package outside the graph can bound an assumed Python to


def outside_python_bound(st: Stack) -> tuple[set[str], str] | None:
    """The Pythons the stack's versions outside the graph run on, by their own PyPI metadata: requires_python where they
    set it (pip enforces it), else up to the newest Python their classifiers name; and, for those and for exact pins of
    packages not in the catalog, only the Pythons they have Linux wheels for when every wheel is for one CPython version
    (no pure-Python or abi3 wheel). pythonindia/junction pins Django 1.9 (classifiers: Python 3.4, 3.5), and the scan
    assumed Python 3.8 from the packages in the graph alone. None: nothing outside the graph says, or the PyPI checks
    are off (LOCKSTEP_CHECK=0)."""
    import os

    from packaging.specifiers import InvalidSpecifier, SpecifierSet
    from packaging.version import Version

    from .catalog import product_index
    from .pins import _fetch_meta, _pin_version
    if os.environ.get("LOCKSTEP_CHECK", "1") == "0":
        return None
    index = product_index()
    cands = {f"3.{i}" for i in range(OLDEST_PYTHON_SAID, 16)}
    allowed, said = set(cands), []
    outside = [(p, index[p]["title"], _pin_version((st.pins or {}).get(p) or "") or comp.cycle, True)
               for p, comp in sorted(st.unknown.items()) if index.get(p, {}).get("ecosystem") == "pypi"]
    # pins of packages not in the catalog, by their wheels alone: their classifiers are often stale, and a pure-Python
    # release runs on Pythons newer than it names
    outside += [(p, p, v, False) for p, line in sorted((st.pins or {}).items())
                if index.get(p, {}).get("ecosystem") != "pypi" and (v := _pin_version(line))]
    for p, name, version, declared in outside:
        meta = _fetch_meta(p, version)
        if not meta:
            continue
        title = f"{name} {version}"
        ok, why = set(cands), []
        if declared and meta.get("requires_python"):
            try:
                spec = SpecifierSet(meta["requires_python"])
            except InvalidSpecifier:
                spec = None
            if spec is not None:
                ok = {c for c in cands if spec.contains(f"{c}.0") or spec.contains(f"{c}.99")}
                why.append(f"requires Python {meta['requires_python']}")
        elif declared and meta.get("python_classifiers"):
            top = max(meta["python_classifiers"], key=Version)
            ok = {c for c in cands if Version(c) <= Version(top)}
            why.append(f"declares Python {', '.join(meta['python_classifiers'])} (classifiers)")
        # Linux wheels for some Pythons only, none pure-Python or abi3: no other Python installs it without a source
        # build, the rule the graph's own releases are held to (lockstep/build.py) and verify's "no wheel for Python
        # 3.10 on any platform". hermanTenuki/ASCII-Generator.site: opencv-python 4.4.0.44 (requires_python >=3.6,
        # wheels cp36-cp38) and Python 3.10 assumed, so a step with no badge failed to install
        tags = meta.get("wheel_tags") or []
        cp = sorted(int(t[3:]) for t in tags if t.startswith("cp3") and t[3:].isdigit())
        if cp and len(cp) == len(tags) and not meta.get("abi3"):
            wheels = {c for c in cands if int(c.split(".")[1]) in cp}
            if ok - wheels:
                ok &= wheels
                why.append(f"has Linux wheels for Python 3.{cp[0]}" + (f"–3.{cp[-1]}" if len(cp) > 1 else "") + " only")
        if not why:
            continue
        said.append(f"{title} " + " and ".join(why))
        allowed &= ok
    return (allowed, "; ".join(said)) if said else None


def infer_python(conn, st: Stack) -> None:
    """No Python version anywhere in the repo: assume the newest Python every pinned package runs on (declared, or
    allowed but undeclared), no newer than the newest any of them declares, nor than the versions outside the graph run
    on (outside_python_bound); and say so."""
    from packaging.version import Version

    from .catalog import product_index
    index = product_index()
    rels = [f"{p}-{c.cycle}" for p, c in st.components.items() if index.get(p, {}).get("ecosystem") == "pypi"]
    if "python" in st.components or "python" in st.unknown or not rels:
        return
    outside = outside_python_bound(st)
    if outside and outside[0]:
        graph_pys = {r["c"] for r in G.rows(conn, "MATCH (r:Release {product: 'python'}) RETURN r.cycle AS c")}
        if not outside[0] & graph_pys:
            # every Python they run on is older than the graph: that one, outside the graph, moved in by the plan
            best = max(outside[0], key=Version)
            st.unknown["python"] = Component(best, "self")
            st.notes = [n for n in st.notes if not n.startswith("no Python version found")]
            st.notes.append(f"no Python version found (runtime.txt, .python-version, a Dockerfile, pyproject.toml): "
                            f"assumed Python {best}, the newest the versions outside the graph run on ({outside[1]}), "
                            "older than the graph covers: the plan moves it in first. If you run another, set it in a "
                            "lockstep.yml")
            return
    runs: dict[str, set] = {}
    declared: set = set()
    for row in G.rows(conn, """MATCH (r:Release)-[e:COMPATIBLE_WITH|UNDECLARED]->(py:Release {product: 'python'})
                               WHERE r.name IN $rels RETURN r.name AS r, py.cycle AS py, type(e) AS t""", {"rels": rels}):
        runs.setdefault(row["r"], set()).add(row["py"])
        if row["t"] == "COMPATIBLE_WITH":
            declared.add(row["py"])
    if not runs or not declared:
        return
    cap = max(declared, key=Version)
    common = {py for py in set.intersection(*runs.values()) if Version(py) <= Version(cap)}
    bounded = None
    if outside and outside[0] and common & outside[0] and common - outside[0]:
        common, bounded = common & outside[0], outside[1]
    if not common:
        # No Python runs every pin (briancappello/flask-react-spa: filelock 3 is read as Python 3.10+, psycopg2-binary
        # 2.8.4 stops at 3.8): no Python was planned at all, Flask went to "not planned", and only verify's "no Python
        # version" said why. The Python the most pins run on instead (the newest of those), the rest named, so the
        # plan has a Python side, and its first steps move or flag the pins that don't run on it.
        common = {py for rs in runs.values() for py in rs if Version(py) <= Version(cap)}
        top = max(sum(py in rs for rs in runs.values()) for py in common)
        common = {py for py in common if sum(py in rs for rs in runs.values()) == top}
    best = max(common, key=Version)
    # no newer than the newest Python released by the commit's date: what the repo most likely ran, not one that came
    # out years after it (Flask-Foundation, committed Aug 2021, got Python 3.15)
    from .scan import commit_date
    committed = commit_date(st.source) if st.source else None
    dated = None
    if committed:
        out = {r["c"] for r in G.rows(conn, "MATCH (r:Release {product: 'python'}) WHERE r.released IS NOT NULL "
                                           "RETURN r.cycle AS c, toString(r.released) AS d") if r["d"][:10] <= committed}
        if {py for py in common if py in out} and max((py for py in common if py in out), key=Version) != best:
            dated = best = max((py for py in common if py in out), key=Version)
    limits = [r for r in sorted(runs) if max(runs[r], key=Version) == best][:3]
    st.components["python"] = Component(best, "self")
    st.notes = [n for n in st.notes if not n.startswith("no Python version found")]
    names = [index[r.rsplit("-", 1)[0]]["title"] + " " + r.rsplit("-", 1)[1] for r in limits]
    misfits = [r for r in sorted(runs) if best not in runs[r]]
    if misfits:
        title = lambda r: index[r.rsplit("-", 1)[0]]["title"] + " " + r.rsplit("-", 1)[1]
        span = lambda r: f"{min(runs[r], key=Version)}–{max(runs[r], key=Version)}"
        shown = ", ".join(f"{title(r)} ({span(r)})" for r in misfits[:3]) + (f" and {len(misfits) - 3} more"
                                                                             if len(misfits) > 3 else "")
        st.notes.append(f"no Python version found (runtime.txt, .python-version, a Dockerfile, pyproject.toml), and no "
                        f"Python runs every pin: assumed Python {best}, the newest of those the most pinned packages run "
                        f"on ({len(runs) - len(misfits)} of {len(runs)}"
                        + (f", released by the date of the commit scanned, {committed}" if dated else "")
                        + f"); not on it: {shown}. If you run another, set it with --set python=<version> or in a "
                        "lockstep.yml")
        return
    why = (", ".join(names) + (" runs" if len(names) == 1 else " run") + " on nothing newer") if names \
        else "no pinned package declares anything newer"
    if bounded:
        why = f"{bounded}"
    if dated:
        st.notes.append(f"no Python version found (runtime.txt, .python-version, a Dockerfile, pyproject.toml): assumed "
                        f"Python {best}, the newest released by the date of the commit scanned ({committed}) that every "
                        "pinned package runs on. If you run another, set it in a lockstep.yml")
        return
    st.notes.append(f"no Python version found (runtime.txt, .python-version, a Dockerfile, pyproject.toml): assumed "
                    f"Python {best}, the newest every pinned package runs on ({why}). If you run another, set it in "
                    "a lockstep.yml")


def pinned_version(stack, product: str, cycle: str) -> str | None:
    """The version the project pins, where it differs from the graph's node for it: a node for part of a release line
    is named by that part's last patch (pytz 2020.1 is in the graph's "2020.4" node, releases 2020.1 to 2020.4; mypy
    0.770 in "0.910"), and showing the node's name reads as a version the project doesn't pin."""
    from .pins import _pin_version
    from .stack import _pypi_cycles, resolve_cycle
    part = next((c for c in _pypi_cycles(product) if c["cycle"] == cycle), None)
    if not part or part.get("line", cycle) == cycle:
        return None  # a whole release line (Jinja2 2.11): its name is a line, not a version
    v = _pin_version((stack.pins or {}).get(product) or "")
    return v if v and v != cycle and resolve_cycle(product, v) == cycle else None


def _pinned_in_part(stack, product: str, cycle: str) -> dict:
    v = pinned_version(stack, product, cycle)
    return {"pinned": v} if v else {}


def scan(target: str, name: str | None = None, save: bool = False, store: Path | str = STORE_DIR,
         exclude: list[str] | None = None, components: dict[str, str] | None = None) -> dict:
    from .scan import scan_project
    st = scan_project(target, name=name, exclude=exclude, components=components)
    if save and not st.components and not st.unknown:
        st.notes.append("nothing the graph covers was found, so the stack was not saved")
        save = False
    with G.open_store(store, read_only=not save) as conn:
        infer_python(conn, st)
        if save:
            G.save_stack(conn, st)
    return {"name": st.name, "source": st.source, "saved": save,
            "components": {p: {"cycle": c.cycle, "provided_by": c.provided_by, **_pinned_in_part(st, p, c.cycle)}
                           for p, c in st.components.items()},
            "outside_graph": {p: {"cycle": c.cycle, "provided_by": c.provided_by} for p, c in st.unknown.items()},
            # components plans set aside as development-only (they stay in "components": check counts them)
            "set_aside": sorted(p for p in st.dev if p in st.components or p in st.unknown),
            "notes": st.notes, **({"not_read": st.not_read} if getattr(st, "not_read", None) else {})}


def cypher(query: str, params: dict | None = None, store: Path | str = STORE_DIR, write: bool = False) -> list[dict]:
    with G.open_store(store, read_only=not write) as conn:
        return _clean(G.rows(conn, query, params or {}))
