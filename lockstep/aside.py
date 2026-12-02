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
import time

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
    t0 = time.monotonic()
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
        if time.monotonic() + QUICK_SECONDS + 10 > deadline:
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
        seconds=max(5.0, deadline - time.monotonic()))
    if better.problems or better.struggled:
        return plan
    better.set_aside = sorted(aside)
    end = dict(better.end or {})
    notes = []
    for p in sorted(aside):
        a = f"{p}-{stack.components[p].cycle}"
        if a not in sub.releases:
            continue
        missing = [pl.title(end[q]) for q in sub.requires.get(a, {}) if q in end and not pl.declared_ok(a, end[q])]
        fits = [r for r in sub.by_product.get(p, [])
                if all(pl.declared_ok(r, end[q]) for q in sub.requires.get(r, {}) if q in end)
                and all(pl.declared_ok(c, r) for c in end.values() if p in sub.requires.get(c, {}))]
        suggestion = (f"The plan's end state runs with {pl.title(fits[-1])}: upgrade to it alongside the steps that move "
                      f"{', '.join(sorted({pl.title(end[q]).rsplit(' ', 1)[0] for q in sub.requires.get(a, {}) if q in end and q in stepwise})) or 'its partners'}, "
                      "and test it." if fits else "No release of it declares the plan's end state: test it, or replace it.")
        notes.append(f"TEST (set aside): {pl.title(a)} was planned separately: with it in, no order of deploys fit the "
                     "search budget. " + (f"As it is, it doesn't declare {', '.join(missing)}. " if missing else "")
                     + suggestion)
    better.notes = [f"Set aside so the rest could be planned as one: {', '.join(pl.title(f'{p}-{stack.components[p].cycle}') for p in sorted(aside))} "
                    f"({len(aside)} of {len(plugins)} {', '.join(sorted(product_index()[q]['title'] for q in stepwise))} "
                    f"plugins; chosen in {time.monotonic() - t0:.0f} s). Each has its own note below."] + better.notes + notes
    return better
