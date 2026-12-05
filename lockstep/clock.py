"""Planning's clock: work done, not seconds passed.

Every planning budget (`plan --budget`, the 180 s retry, the set-aside and spine trials, the exact search's slice) is
measured on this clock, so the same stack gets the same plan on any machine and under any load: feldroy/everycheese
planned 15 deploys in one run and 17 in the next when the budgets were wall-clock seconds on a busy machine.

One unit is one successor the search generates; expanding a state counts STATE_UNITS, and building a planner for a
trial PLANNER_UNITS. UNITS_PER_SECOND turns the budgets, still given in seconds, into units. It was set on the reference machine (a 2-core
ARM64 VM) so that the six example plans come out exactly as the wall-clock planner made them there (14,000 and 20,000
both do; 20,000 leaves bakerydemo's exact search, 160,000 units, clear of EXACT_MAX_SECONDS). A unit costs from 50 to
100 microseconds there, depending on the stack, so a budget takes from half to all of its seconds. A slower machine
takes longer for the same plan, and a wall-clock guard (WALL_FACTOR times the budget) stops a search that runs far past
it, saying so in the plan's notes.
"""
from __future__ import annotations

import threading
import time

UNITS_PER_SECOND = 20_000.0
STATE_UNITS = 15
PLANNER_UNITS = 2_000
WALL_FACTOR = 4.0  # a search stops once it has taken this many times its budget in real seconds (a much slower machine)

_local = threading.local()  # each thread's own count: plans made at once (the MCP server) don't move each other's clock


def tick(units: int) -> None:
    _local.units = getattr(_local, "units", 0) + units


def now() -> float:
    """This thread's planning work so far, in reference seconds."""
    return getattr(_local, "units", 0) / UNITS_PER_SECOND


def wall() -> float:
    return time.monotonic()
