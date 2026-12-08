"""When the full search can't plan a stack within budget, set a few components aside and plan the rest.

The search interleaves every plugin's moves with each stepping stone of its framework (Django 3.1 -> 3.2 -> ... -> 5.2).
With many plugins that interleaving outgrows the budget, and the last-resort search keeps them all on undeclared pairs,
flagging every framework step TEST. Instead: plan the core (OS, runtimes, databases, frameworks, and the libraries not
tied to a stepwise framework), add the framework's plugins back one at a time with a quick trial search, and set aside
the ones that don't fit. The rest is planned with the full search, as one plan, and each set-aside component gets its own
TEST note naming the release that runs with the plan's end state.
"""
from __future__ import annotations

import datetime as dt
from . import clock

from .catalog import product_index
from .planner import OS_PRODUCTS, Plan, Planner, Subgraph
from .stack import Stack

QUICK_STATES = 4000   # a trial is a short search: it only has to show that a plan exists
QUICK_SECONDS = 8.0
MAX_TRIALS = 12


def _trial(sub: Subgraph, stack: Stack, keep: set[str], until: dt.date, targets: dict, step_releases: bool) -> bool:
    st = Stack(name=stack.name, components={p: c for p, c in stack.components.items() if p in keep},
               unknown=dict(stack.unknown))
    plan = Planner(sub, st, until, targets, step_releases=step_releases).search(
        QUICK_STATES, seconds=QUICK_SECONDS, fast_states=QUICK_STATES, last_resort=False)
    return not plan.problems and not plan.struggled


def plan_with_set_aside(conn, stack: Stack, until: dt.date, targets: dict, step_releases: bool, plan: Plan,
                        deadline: float = float("inf")) -> Plan:
    """plan came from the full search and struggled. Return a better plan with a few components set aside, or plan
    (with plan.aside_cut set when the deadline stopped the trials)."""
    t0 = clock.now()
    sub = Subgraph.load(conn, list(stack.components) + list(stack.unknown))
    pl = Planner(sub, stack, until, targets, step_releases=step_releases)
    stepwise = {p for p in stack.components if pl.stepwise(p)}
    if not stepwise:
        return plan

    def coupled(p: str) -> bool:
        return any(q in sub.requires.get(r, {}) for r in sub.by_product.get(p, []) for q in stepwise)

    plugins = [p for p in stack.components if p not in stepwise and not pl.anchored(p) and p not in OS_PRODUCTS
               and stack.components[p].provided_by != "os" and coupled(p)]
    if not plugins:
        return plan
    core = set(stack.components) - set(plugins)
    def out_of_time() -> bool:  # room for one more trial and the final plan?
        if clock.now() + QUICK_SECONDS + 10 > deadline:
            plan.aside_cut = True
            return True
        return False
    if out_of_time() or not _trial(sub, stack, core, until, targets, step_releases):
        return plan  # even without the plugins it doesn't plan quickly: setting them aside won't help
    # Fewest release lines to cross first, so the plugins that need the most interleaving are the ones set aside
    span = lambda p: len(sub.by_product.get(p, [])) - (sub.by_product.get(p, []).index(f"{p}-{stack.components[p].cycle}")
                                                      if f"{p}-{stack.components[p].cycle}" in sub.by_product.get(p, []) else 0)
    kept, aside = set(core), []
    for i, p in enumerate(sorted(plugins, key=lambda p: (span(p), p))):
        if out_of_time():
            return plan
        if i < MAX_TRIALS and _trial(sub, stack, kept | {p}, until, targets, step_releases):
            kept.add(p)
        else:
            aside.append(p)
    if not aside:
        return plan
    rest = Stack(name=stack.name, components={p: c for p, c in stack.components.items() if p in kept},
                 description=stack.description, source=stack.source, unknown=dict(stack.unknown), pins=dict(stack.pins))
    better = Planner(sub, rest, until, targets, step_releases=step_releases).search(
        seconds=max(5.0, deadline - clock.now()))
    if better.problems or better.struggled:
        return plan
    better.set_aside = sorted(aside)
    notes = _aside_notes(pl, sub, stack, aside, dict(better.end or {}), stepwise)
    better.notes = [f"Set aside so the rest could be planned as one: {', '.join(_named(pl, stack, p) for p in sorted(aside))} "
                    f"({len(aside)} of {len(plugins)} {', '.join(sorted(product_index()[q]['title'] for q in stepwise))} "
                    f"plugins; chosen in {clock.now() - t0:.0f} s). Each has its own note below."] + better.notes + notes
    return better


def _named(pl: Planner, stack: Stack, p: str) -> str:
    """A set-aside component as the project pins it: antkahn/flask-api-starter-kit pins SQLAlchemy==1.3.4, in the graph's
    "1.3.15" node (1.3.0 to 1.3.15), and "set aside: SQLAlchemy 1.3.15" named a version it never pinned, while a step of
    the same plan said "raises SQLAlchemy 1.3.4 → 1.4.54" (the step lines name the pin since 7422060)."""
    from .api import pinned_version
    name = f"{p}-{stack.components[p].cycle}"
    v = pinned_version(stack, p, stack.components[p].cycle)
    return f"{pl.rel(name)['title']} {v}" if v else pl.title(name)


def _declared(spec: str) -> str:
    """A REQUIRES spec as words: "Python none" (classifiers naming no version the graph covers) is "no Python version";
    "Pillow none (<6.0,>=4.0.0)" (a range no release line in the graph falls in) is the range itself."""
    import re
    m = re.match(r"^(.+?) none(?: \((.*)\))?$", spec)
    if not m:
        return spec
    return f"{m.group(1)} {m.group(2)}" if m.group(2) else f"no {m.group(1)} version"


def _aside_notes(pl: Planner, sub: Subgraph, stack: Stack, aside: list[str], end: dict, stepwise: set[str]) -> list[str]:
    """One TEST note per set-aside component: what it doesn't declare, and the release that runs with the end state."""
    notes = []
    for p in sorted(aside):
        a = f"{p}-{stack.components[p].cycle}"
        if a not in sub.releases:
            continue
        short = [q for q in sub.requires.get(a, {}) if q in end and not pl.declared_ok(a, end[q])]
        missing = [pl.title(end[q]) for q in short]
        # the range it does declare, as its metadata says it (django-import-export 2.4: Django 2.0, 2.1, 2.2, 3.0, 3.1)
        ranges = [_declared(sub.requires[a][q].get("spec") or "") for q in short]
        evs = sorted({{"classifier": "classifiers"}.get(sub.requires[a][q].get("evidence") or "", sub.requires[a][q].get("evidence") or "")
                      for q in short} - {""})
        fits = [r for r in sub.by_product.get(p, [])
                if all(pl.declared_ok(r, end[q]) for q in sub.requires.get(r, {}) if q in end)
                and all(pl.declared_ok(c, r) for c in end.values() if p in sub.requires.get(c, {}))]
        movers = sorted({pl.title(end[q]).rsplit(' ', 1)[0] for q in sub.requires.get(a, {}) if q in end and q in stepwise})
        suggestion = (f"The plan's end state runs with {pl.title(fits[-1])}: upgrade to it alongside the steps that move "
                      f"{', '.join(movers) or 'its partners'}, and test it." if fits else
                      "No release of it declares the plan's end state: test it, or replace it.")
        notes.append(f"TEST (set aside): {_named(pl, stack, p)} was planned separately: with it in, no order of deploys fit the "
                     "search budget. " + (f"As it is, it declares {' and '.join(x for x in ranges if x)}"
                                           + (f" ({', '.join(evs)})" if evs else "") + f", not {' or '.join(missing)}. "
                                           if missing and any(ranges) else
                                           f"As it is, it doesn't declare {', '.join(missing)}. " if missing else "")
                     + suggestion)
    return notes


SPINE_SECONDS = 20.0  # the spine fallback's own time, after the full search ran out of its budget


def plan_spine(conn, stack: Stack, until: dt.date, targets: dict, step_releases: bool,
               seconds: float = SPINE_SECONDS) -> Plan | None:
    """The full search ran out of budget with no order of deploys. Plan the spine first: the OS, runtimes, databases and
    frameworks (and the components outside the graph, which only move in), with every component on other tracks. Then
    add the spine's libraries back: those whose release declares what it runs on today and whose newest declares the
    spine's end state as one group, the rest one at a time while time remains. What doesn't fit is set aside, each with
    a TEST note naming the release that runs with the end state. None: even the spine doesn't plan quickly."""
    t0 = clock.now()
    deadline = t0 + seconds
    sub = Subgraph.load(conn, list(stack.components) + list(stack.unknown))
    pl = Planner(sub, stack, until, targets, step_releases=step_releases)
    spine = {p for p in stack.components if pl.anchored(p) or pl.stepwise(p) or p in OS_PRODUCTS
             or stack.components[p].provided_by == "os"}
    if not spine:
        return None
    # what a framework itself requires moves with it (Flask: Werkzeug, Jinja2, itsdangerous, click)
    frameworks = {p for p in spine if product_index().get(p, {}).get("kind") == "framework"}
    spine |= {q for p in frameworks for r in sub.by_product.get(p, []) for q in sub.requires.get(r, {})
              if q in stack.components}
    on_spine = set().union(*[t for t in pl.tracks() if t & spine])
    candidates = sorted(p for p in stack.components if p in on_spine and p not in spine)
    if not candidates:
        return None

    def trial(keep: set[str]) -> Plan | None:
        secs = min(QUICK_SECONDS, deadline - clock.now())
        if secs < 1:
            return None
        st = Stack(name=stack.name, components={p: c for p, c in stack.components.items() if p in keep},
                   description=stack.description, source=stack.source, unknown=dict(stack.unknown), pins=dict(stack.pins))
        plan = Planner(sub, st, until, targets, step_releases=step_releases).search(
            QUICK_STATES, seconds=secs, fast_states=QUICK_STATES, last_resort=False)
        return plan if not plan.problems and not plan.struggled else None

    kept = set(stack.components) - set(candidates)
    best = trial(kept)
    if best is None:
        return None
    end = dict(best.end or {})
    stepwise = {p for p in spine if pl.stepwise(p)}

    def end_ok(p: str) -> bool:  # some release declares the spine's end state
        return any(all((r, end[q]) in sub.compat for q in sub.requires.get(r, {}) if q in spine and q in end)
                   for r in sub.by_product.get(p, []))

    def declares(p: str) -> bool:  # and the release in use declares what it runs on today
        a = f"{p}-{stack.components[p].cycle}"
        return a in sub.releases and end_ok(p) and all(
            (a, best.start[q]) in sub.compat for q in sub.requires.get(a, {}) if q in spine and best.start.get(q))

    def add(group: list[str]) -> None:
        nonlocal best, kept
        if not group or clock.now() + 1 > deadline:
            return
        got = trial(kept | set(group))
        if got is not None:
            best, kept = got, kept | set(group)
        elif len(group) > 1:
            add(group[:len(group) // 2])
            add(group[len(group) // 2:])
    safe = [p for p in candidates if declares(p)]
    add(safe)
    # one at a time: those whose release in use declares nothing, plugins of the framework first. None of a component's
    # releases declaring the end state: a strict plan can't hold it, so it is set aside without a trial
    for p in sorted({q for q in candidates if q not in safe and end_ok(q)}, key=lambda p: (not any(q in stepwise for r in sub.by_product.get(p, [])
                                                                        for q in sub.requires.get(r, {})), p)):
        add([p])
    aside = sorted(set(candidates) - kept)
    best.set_aside = aside
    notes = _aside_notes(pl, sub, stack, aside, dict(best.end or {}), stepwise)
    names = ", ".join(sorted(product_index().get(q, {}).get("title", q) for q in spine if q not in OS_PRODUCTS))
    best.notes = [f"Planned the spine first: the full search found no order of deploys for all {len(stack.components)} "
                  f"components in its budget, so {names} and what moves with them were planned first "
                  f"({len(candidates) - len(aside)} of {len(candidates)} of their libraries added back, "
                  f"{clock.now() - t0:.0f} s more)"
                  + (f"; set aside: {', '.join(_named(pl, stack, q) for q in aside)}, each with a note below."
                     if aside else ".")] + best.notes + notes
    return best


def dev_note(conn, stack: Stack, plan: Plan, dev: list[str]) -> str:
    """Development-only requirements (black, pytest, django-debug-toolbar from requirements/local.txt) don't run in
    production, so the plan leaves them out of its deploys. One note says which release of each fits its end state."""
    sub = Subgraph.load(conn, list(stack.components) + list(stack.unknown))
    pl = Planner(sub, stack, plan.until, {}, step_releases=True)
    end = dict(plan.end or {}) or {p: f"{p}-{c.cycle}" for p, c in stack.components.items() if p not in dev}
    index = product_index()
    pins, keep, test, stuck, older = [], [], [], [], []

    def fits(p: str, r: str, ok) -> bool:
        return all(ok(r, end[q]) for q in sub.requires.get(r, {}) if q in end) and \
            all(ok(c, r) for c in end.values() if p in sub.requires.get(c, {}))
    for p in dev:
        if p not in sub.by_product or p not in index:
            continue  # a dev requirement outside the catalog: nothing to plan it with
        cur = f"{p}-{stack.components[p].cycle}" if p in stack.components else None
        if p in stack.unknown:
            older.append(f"{index[p]['title']} {stack.unknown[p].cycle}")
        title = f"{index[p]['title']} {(stack.components.get(p) or stack.unknown[p]).cycle}"
        declared = [r for r in sub.by_product[p] if fits(p, r, pl.declared_ok)]
        if cur and cur in declared:
            keep.append(title)
            continue
        if declared:
            r = declared[-1]
        else:
            allowed = [r for r in sub.by_product[p] if fits(p, r, lambda a, b: pl.declared_ok(a, b) or (a, b) in sub.undeclared)]
            if not allowed:
                stuck.append(title)
                continue
            r = allowed[-1]
            test.append(pl.title(r))
        latest = sub.releases[r].get("latest") or sub.releases[r]["cycle"]
        pins.append(f"{p}@{latest}" if index[p].get("ecosystem") == "npm" else f"{p}=={latest}")
    names = [f"{index[p]['title']} {(stack.components.get(p) or stack.unknown[p]).cycle}" for p in dev
             if p in index and (p in stack.components or p in stack.unknown)]
    text = (f"Set aside as development-only: {', '.join(names)} "
            + ("is a development tool, or appears only in development requirements" if len(names) == 1 else
               "are development tools, or appear only in development requirements")
            + ", which don't run in production, so the deploys and their per-step checks leave them out.")
    if plan.problems:
        return text + " The plan doesn't reach its end state yet, so which of their releases fit it isn't known."
    if pins:
        text += f" With the plan's end state, pin: {', '.join(pins)} (each the newest release that declares it"
        text += f"; {', '.join(test)}: undeclared, test it)." if test else ")."
    if keep:
        text += f" {', '.join(keep)} already fit{'s' if len(keep) == 1 else ''} it."
    if older:
        text += f" {', '.join(older)} {'is' if len(older) == 1 else 'are'} older than the graph covers: test the move."
    if stuck:
        text += f" No release of {', '.join(stuck)} is allowed with it: replace {'it' if len(stuck) == 1 else 'them'}."
    rest = [n for n in stack.dev if n not in dev]
    if rest:
        text += f" The per-step checks also leave out the other development-only pins: {', '.join(rest)}."
    return text
