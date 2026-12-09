"""Plan the order of upgrades that keeps every intermediate stack compatible.

The planner reads the compatibility subgraph around a stack's products from
Relate (graph.SUBGRAPH_* queries), then searches over stack states:

  state   one release per product
  move    one deploy. Either bump one component, step the OS to its next
          release (which also moves every runtime or database the stack takes
          from the OS), or replace a deprecated product with its successor.
          When a bump breaks an edge that only a simultaneous bump can fix,
          the move carries those bumps too: a *lockstep* move.
  valid   every REQUIRES edge between components is met by a COMPATIBLE_WITH
          edge (or the two releases already run together today), and every
          OS-provided component is one the OS SHIPS
  goal    nothing past end of life on the target date, no deprecated
          products, plus any explicit targets ("django=5.2")

Products that share no edges (say, the Python backend and the Node.js
frontend build) are planned as separate tracks. Within a track, A* finds the
cheapest plan: each deploy costs 1, and each extra component dragged into a
lockstep move costs 10, so lockstep moves appear only when no safe order of
single moves exists. Afterwards every step is explained with the graph edges
that force its position in the order.
"""
from __future__ import annotations

import datetime as dt
import heapq
import itertools
import re
from dataclasses import dataclass, field

from packaging.version import InvalidVersion, Version

from . import clock
from . import graph as G
from .stack import OS_PRODUCTS, Stack

# Components with lifecycles: the planner fixes a target release for these before searching
ANCHOR_KINDS = {"os", "runtime", "database", "framework"}
UNDECLARED_COST = 5.0  # per pair relying on an UNDECLARED edge, in relaxed mode (only when nothing declared reaches the goal)
BREAKING_COST = 2.0  # crossing a breaking release (data/curated/breaking.yml): only when the goal needs it
# A* budgets. The exact search finds the fewest deploys; when it runs out of states (stacks with many libraries
# that can move in any order), a weighted search (f = g + w*h) finds a valid plan that may be a little longer.
# Budgets count expanded states and generated successors (the real work); bakerydemo, the largest example,
# needs 16k states and 165k successors exactly.
EXACT_STATES = 20_000
MAX_SUCCESSORS = 200_000
FAST_STATES = 20_000
FAST_SUCCESSORS = 150_000
FAST_WEIGHTS = (3.0, 8.0)  # tried in turn: closer to the shortest plan first, then greedier
LOCKSTEP_COST = 10.0  # high: a lockstep move only when no safe order of single moves exists
BATCH_MIN_TRACK = 15  # the faster search may batch library upgrades on tracks this big (CTFd: 17 components)
BATCH_COST = 0.5  # per library beyond the first in a batch deploy
# The exact search gives up after EXACT_SECONDS, but only past EXACT_FLOOR states: every exact search that succeeds on
# the examples needs fewer (bakerydemo: 7,123), so their plans don't depend on the machine; a search that would run
# out of budget anyway (a stack with django-allauth's 57 release lines) hands over to the faster one sooner
EXACT_FLOOR = 8000
EXACT_SECONDS = 4.0
EXACT_MAX_SECONDS = 12.0  # and after this whatever the floor (CTFd: 380 states/s); bakerydemo's needs 2.7 s
EXACT_SLOW = EXACT_FLOOR // 4  # fewer states than this by EXACT_SECONDS: too slow to finish (knboard: 350 states/s)
FAST_SECONDS = 5.0
LAST_RESORT_SECONDS = 6.0  # kept back from the budget, so the last-resort search always gets to run  # each faster (weighted) attempt hands over after this; the plans it finds take well under a second
MOVES_MAX = 5       # unrelated upgrades per deploy: a bigger plain deploy is cut into stacks that each keep every edge
SPLIT_MIN = 5       # a faster search's lockstep step this big, crossing a breaking release, is split if it can be
# The undeclared-pairs memo keeps at most this many states, then starts over (a cache: the work clock counts no
# lookups, so the plan is the same). Each is keyed by the state's release names, which name their products: keyed by
# (product, release) pairs, and kept by every set-aside trial planner, it took getredash/redash's plan (54 components)
# to 2 GB, and the claim sweep's memory guard stopped it
UNDECLARED_MEMO_MAX = 300_000
PLAN_SECONDS = 30   # the whole plan, set-aside included (lockstep plan --budget); past it, the best plan found so far. Every budget here is on the work clock (lockstep/clock.py), so a plan doesn't depend on the machine's load


def _v(s: str) -> Version:
    try:
        return Version(s)
    except InvalidVersion:
        return Version("0")


@dataclass
class Subgraph:
    releases: dict[str, dict]
    by_product: dict[str, list[str]]
    compat: dict[tuple[str, str], dict]
    requires: dict[str, dict[str, dict]]
    ships: dict[str, dict[str, list[str]]]
    ship_info: dict[tuple[str, str], dict]
    next_of: dict[str, str]
    replaced: dict[str, dict]
    undeclared: dict[tuple[str, str], dict] = field(default_factory=dict)
    paths: dict[str, dict] = field(default_factory=dict)  # product -> {path, source}: upgrade rules

    @classmethod
    def load(cls, conn, products: list[str]) -> "Subgraph":
        replaced = {r["product"]: r for r in G.rows(conn, G.SUBGRAPH_REPLACED, {"products": products})}
        products = sorted(set(products) | {r["replacement"] for r in replaced.values()})
        releases = {}
        for r in G.rows(conn, G.SUBGRAPH_RELEASES, {"products": products}):
            r["eol"] = G.to_date(r["eol"])
            r["released"] = G.to_date(r["released"])
            releases[r["name"]] = r
        by_product: dict[str, list[str]] = {}
        for name, r in releases.items():
            by_product.setdefault(r["product"], []).append(name)
        for p in by_product:
            by_product[p].sort(key=lambda n: _v(releases[n]["cycle"]))
        compat = {(r["a"], r["b"]): r for r in G.rows(conn, G.SUBGRAPH_COMPAT, {"products": products})}
        requires: dict[str, dict[str, dict]] = {}
        for r in G.rows(conn, G.SUBGRAPH_REQUIRES, {"products": products}):
            requires.setdefault(r["a"], {})[r["product"]] = r
        # Sorted, so explanations come out in the same order whatever order the store returns rows in
        requires = {a: dict(sorted(v.items())) for a, v in requires.items()}
        ships: dict[str, dict[str, list[str]]] = {}
        ship_info = {}
        for r in G.rows(conn, G.SUBGRAPH_SHIPS, {"products": products}):
            ships.setdefault(r["os"], {}).setdefault(r["product"], []).append(r["release"])
            ship_info[(r["os"], r["release"])] = r
        next_of = {r["a"]: r["b"] for r in G.rows(conn, G.SUBGRAPH_NEXT, {"products": products})}
        undeclared = {(r["a"], r["b"]): r for r in G.rows(conn, G.SUBGRAPH_UNDECLARED, {"products": products})}
        paths = {r["name"]: r for r in G.rows(conn, G.SUBGRAPH_PRODUCTS, {"products": products})}
        return cls(releases, by_product, compat, requires, ships, ship_info, next_of, replaced, undeclared, paths)


# a target's reason at the step that reaches it (api.default_goal_why rewrites it where the plan, not you, set it)
ASKED = "You asked for {title} {v} or later."


@dataclass
class Step:
    n: int
    action: str                      # "upgrade" | "os-upgrade" | "replace" | "lockstep"
    moves: list[tuple[str, str]]     # (from release, to release)
    track: str = ""
    untested: list[tuple[str, str]] = field(default_factory=list)  # pairs relying on UNDECLARED edges
    n_primary: int = 1               # moves[n_primary:] ride along in lockstep
    summary: str = ""
    why: list[str] = field(default_factory=list)
    safe: list[str] = field(default_factory=list)
    because: list[dict] = field(default_factory=list)  # {release, reason, source}
    breaking: list[dict] = field(default_factory=list)  # {release, note, source}: breaking releases this step crosses
    unverified: list[str] = field(default_factory=list)  # products this step moves from a version outside the graph
    unchecked: list[str] = field(default_factory=list)  # products left outside the graph whose partners this step moves
    outside_conflicts: list = field(default_factory=list)  # new pairs with a release outside the graph its requirements rule out
    major: list[dict] = field(default_factory=list)  # {release, from, majors}: new major versions with no breaking.yml entry
    removes: list[str] = field(default_factory=list)  # action "remove": packages to replace or remove in this deploy
    raises: dict[str, str] = field(default_factory=dict)  # pins outside the graph raised in this step: {name: version}


@dataclass
class Plan:
    stack: str
    until: dt.date
    targets: dict[str, str]
    start: dict[str, str]
    end: dict[str, str] | None
    steps: list[Step]
    problems: list[str] = field(default_factory=list)
    explored: int = 0
    notes: list[str] = field(default_factory=list)
    # set when the full search ran out of budget, or the plan came from the last resort (undeclared support anywhere):
    # api.plan_object then tries setting a few components aside (lockstep/aside.py)
    struggled: bool = False
    out_of_time: bool = False  # the whole plan's time budget ran out during a search
    wall_cut: bool = False  # a search stopped on the wall-clock guard (a much slower machine): it may plan otherwise elsewhere


class Planner:
    def __init__(self, sub: Subgraph, stack: Stack, until: dt.date, targets: dict[str, str] | None = None,
                 step_releases: bool = True):
        self.sub = sub
        clock.tick(clock.PLANNER_UNITS)
        # Follow each project's documented upgrade path (Django, Wagtail: one feature release at a time)
        self.step_releases = step_releases
        self.stack = stack
        self.until = until
        self.today = dt.date.today()
        self.targets = targets or {}
        self.provided = {p: c.provided_by for p, c in stack.components.items()}
        self.os_product = stack.os_product
        # Sorted, so the search is deterministic whatever order the store returns rows in
        self.start = {p: f"{p}-{stack.components[p].cycle}" for p in sorted(stack.components)}
        missing = [n for n in self.start.values() if n not in sub.releases]
        if missing:
            raise ValueError(f"releases not in the graph: {', '.join(missing)}")
        # Pairs that already run together in production count as compatible
        self.observed = {(a, b) for a in self.start.values() for b in self.start.values() if a != b}
        # Relaxed mode also accepts UNDECLARED edges; on only for tracks with no fully declared goal state
        self.relaxed = False
        self.allowed_undeclared: set[tuple[str, str]] | None = None
        self.risk_scale = 1.0
        self.prune = False
        self.deadline = float("inf")  # on the work clock (lockstep/clock.py), like every planning budget
        self.wall_deadline = float("inf")  # real seconds: only a much slower machine reaches it (clock.WALL_FACTOR)
        self.wall_cut = False  # a search stopped at wall_deadline: the plan may differ on a faster machine
        self.out_of_time = False  # the whole plan's budget ran out during a search
        self.fast_slices = 1  # FAST_SECONDS slices for a weighted search (2 after a too-slow exact search)
        self.too_slow = False
        self._undeclared_memo: dict = {}
        self.fast_states = FAST_STATES
        self.last_resort = True
        self.need_undeclared = False
        self.target: dict[str, str] = {}
        # libraries the strict end state keeps in their major: no release past it (an upper bound, never a target)
        self.cap: dict[str, str] = {}
        # Products each product shares REQUIRES edges with (either direction), for fast, memoized checks
        self.partners: dict[str, set[str]] = {}
        for a, reqs in sub.requires.items():
            pa = sub.releases[a]["product"] if a in sub.releases else None
            for q in reqs:
                if pa:
                    self.partners.setdefault(pa, set()).add(q)
                    self.partners.setdefault(q, set()).add(pa)
        self._fits_memo: dict = {}
        self._partner_list: dict = {}
        self._breaks_memo: dict = {}
        self.tolerated = self._classifier_gaps()  # needs sub, kind and breaks; before any pair_ok
        # Versions older than the graph covers: the plan's first steps move each into the graph (flagged UNVERIFIED),
        # so every later step is checked. Never dropped silently.
        self.entries: list[tuple[str, str, str]] = []  # (product, version outside the graph, entry release)
        self.entry_relaxed: set[str] = set()  # entries that fit the stack only with pairs no release declares
        self.entry_problems: list[str] = []
        # Outside the graph, and no release in it fits the rest of the stack: left where it is, and every step that
        # moves one of its partners is flagged UNVERIFIED
        self.excluded: dict[str, str] = {}
        self.notes: list[str] = []
        for p, comp in sorted(getattr(stack, "unknown", {}).items()):
            pseudo = f"{p}-{comp.cycle}"
            rs = sub.by_product.get(p, [])
            if not rs:
                self.entry_problems.append(f"{p} {comp.cycle} is not in the graph, and the graph has no {p} releases.")
                continue
            first = self.rel(rs[0])
            covers = f"{first['title']} {first['cycle']} and later"
            if _v(comp.cycle) > _v(self.rel(rs[-1])["cycle"]):
                if p in OS_PRODUCTS or comp.provided_by == "os" or first["kind"] == "runtime":
                    # every package runs on these: left as they are, no step would be checked
                    self.entry_problems.append(f"{first['title']} {comp.cycle} is newer than the graph covers; rebuild the "
                                               "graph (lockstep fetch && lockstep build).")
                    continue
                # a package newer than the graph (mealie-recipes/mealie at HEAD: openai 3.62.2, the graph's newest openai
                # is 3) is left as it is, as one older than the graph that no release fits: refused, it stopped the plan
                # for all 30 components. Fast-moving packages get there first as the graph ages
                self.excluded[p] = comp.cycle
                n_partners = len(self.partners.get(p, set()) & set(self.start))
                self.notes.append(f"{first['title']} {comp.cycle} is newer than the graph covers (its newest {first['title']} "
                                  f"release in the graph: {self.rel(rs[-1])['cycle']}), so the plan leaves it as it is: steps "
                                  f"that move its {n_partners} partner{'s' if n_partners != 1 else ''} in the stack are "
                                  "flagged UNVERIFIED. A newer graph would check them (optional: lockstep fetch && "
                                  "lockstep build).")
                continue
            if p in OS_PRODUCTS or comp.provided_by == "os":
                self.entry_problems.append(f"{first['title']} {comp.cycle} is older than the graph covers ({covers}). Upgrade it "
                                           "by hand first, or set a covered version in lockstep.yml.")
                continue
            trial = dict(self.start)
            entry = None
            for r in rs:
                trial[p] = r
                if self._fits(trial, p, r):
                    entry = r
                    break
            if entry is None:
                # a release that fits but for pairs no release declares (packages that say nothing about Python, as
                # lucyparsons/OpenOversight's itsdangerous 0.24 and python-dotenv 0.7): still the way in, the step flagged
                # TEST for those pairs. Without it, Python 3.5 was left out and the whole Python side went unplanned
                self.relaxed = True
                self._fits_memo.clear()
                for r in rs:
                    trial[p] = r
                    if self._fits(trial, p, r):
                        entry = r
                        self.entry_relaxed.add(p)
                        break
                self.relaxed = False
                self._fits_memo.clear()
            if entry is None:
                self.excluded[p] = comp.cycle
                n_partners = len(self.partners.get(p, set()) & set(self.start))
                self.notes.append(f"{first['title']} {comp.cycle} is older than the graph covers ({covers}), and no "
                                  f"{first['title']} release in the graph fits the rest of the stack, so the plan leaves it as "
                                  f"it is: steps that move its {n_partners} partner{'s' if n_partners != 1 else ''} in the "
                                  f"stack are flagged UNVERIFIED. Upgrade {first['title']} by hand.")
                continue
            sub.releases[pseudo] = {**self.rel(rs[0]), "name": pseudo, "cycle": comp.cycle, "latest": None, "eol": None,
                                    "released": None, "breaking": None, "breaking_source": None, "unknown": True}
            self.entries.append((p, pseudo, entry))
            self.start[p] = entry
            self.provided[p] = comp.provided_by
        self._fits_memo.clear()
        # When no release of a product is supported until the goal date, aim for its longest-supported one
        self.best_eol: dict[str, dt.date] = {}
        kinds = {self.sub.releases[r]["kind"] for r in self.start.values()}
        if kinds & {"library", "framework"} and "python" not in self.start and "python" not in self.excluded:
            self.notes.append("This stack has no Python version, so Python compatibility is not checked.")
        if "tool" in kinds and "nodejs" not in self.start:
            self.notes.append("This stack has no Node.js version, so Node.js compatibility is not checked.")
        for p in sorted(self.start):
            rs = sub.by_product.get(p, [])
            ahead = rs[rs.index(self.start[p]):] if self.start[p] in rs else rs  # only releases it can move to
            os_p = self.os_product
            if self.provided.get(p) == "os" and os_p in self.start and p not in OS_PRODUCTS:
                # what the OS can provide: the releases it ships, from here on
                oss = rs_os[rs_os.index(self.start[os_p]):] if self.start[os_p] in (rs_os := sub.by_product.get(os_p, [])) else []
                shipped = [r for r in ahead if any(r in sub.ships.get(o, {}).get(p, []) for o in oss)]
                if shipped and all(self.universe(o, r) for o in oss for r in sub.ships.get(o, {}).get(p, []) if r in shipped):
                    eols = [self.sub.releases[r]["eol"] for r in shipped]
                    if eols and all(e is not None and e <= until for e in eols):
                        # no OS upgrade can fix it: the goal leaves it alone rather than chase a newer OS for it
                        self.best_eol[p] = dt.date.min
                        best = max(eols)
                        rel = next(r for r in shipped if self.sub.releases[r]["eol"] == best)
                        t = self.sub.releases[rel]["title"]
                        self.notes.append(
                            f"{t} comes from {self.sub.releases[self.start[os_p]]['title']}'s universe repository, which the OS "
                            f"doesn't support, so it ends with {t} itself: every {t} the OS ships is past its end of life by "
                            f"{until.isoformat()} (the newest, {t} {self.sub.releases[rel]['cycle']}, ends {best.isoformat()}). "
                            f"The plan leaves {t} to the OS; for a supported one, install it from NodeSource or nvm.")
                        continue
            eols = [self.sub.releases[r]["eol"] for r in ahead]
            if eols and all(e is not None and e <= until for e in eols):
                best = max(eols)
                self.best_eol[p] = best
                rel = next(r for r in ahead if self.sub.releases[r]["eol"] == best)
                self.notes.append(f"No {self.sub.releases[rel]['title']} release is supported until {until.isoformat()} yet; "
                                  f"aiming for {self.sub.releases[rel]['title']} {self.sub.releases[rel]['cycle']}, supported until {best.isoformat()}.")


    # ------------------------------------------------------------------ rules

    def _classifier_gaps(self) -> set[tuple[str, str]]:
        """(library, Python) pairs a strict plan keeps rather than crossing a breaking release for. The library's only
        statement about Python is its classifiers (no requires_python, so pip installs it on any Python), they stop
        short of this Python, and every release that declares it is past a breaking release: alerta/alerta's PyJWT 1.7
        (classifiers up to 3.7) moved to 2.9 with Python 3.8, and 2.0 removed the ExpiredSignature it imports. Kept,
        the pair stays undeclared, so the step that brings it is flagged TEST (a classifier is not a requirement)."""
        out = set()
        for a, b in self.sub.undeclared:
            ra = self.sub.releases.get(a)
            if not ra or self.sub.releases.get(b, {}).get("product") != "python" or \
                    (self.sub.requires.get(a, {}).get("python") or {}).get("evidence") != "classifier" or \
                    self.kind(ra["product"]) not in ("library", "tool"):
                continue
            rs = self.sub.by_product.get(ra["product"], [])
            declaring = [r for r in rs[rs.index(a) + 1:] if (r, b) in self.sub.compat] if a in rs else []
            if declaring and all(self.breaks(a, r) for r in declaring):
                out.add((a, b))
        return out

    def rel(self, name: str) -> dict:
        return self.sub.releases[name]

    def _eco(self, p: str) -> str:
        """npm or pypi for libraries and tools (from the catalog); everything else keeps its own deploy."""
        if self.kind(p) not in ("library", "tool") or p in OS_PRODUCTS:
            return "~" + p
        if not hasattr(self, "_ecosystems"):
            from .catalog import product_index
            self._ecosystems = {q: v.get("ecosystem") for q, v in product_index().items()}
        return self._ecosystems.get(p) or "~" + p

    def kind(self, p: str) -> str | None:
        rs = self.sub.by_product.get(p)
        return self.rel(rs[0])["kind"] if rs else None

    def product(self, name: str) -> str:
        return self.sub.releases[name]["product"]

    def pair_ok(self, a: str, b: str) -> bool:
        if (a, b) in self.sub.compat or (a, b) in self.observed or (a, b) in self.tolerated:
            return True
        if not self.relaxed or (a, b) not in self.sub.undeclared:
            return False
        # In relaxed mode, undeclared support is used only between the products the end state needs it for
        return self.allowed_undeclared is None or (self.product(a), self.product(b)) in self.allowed_undeclared

    def declared_ok(self, a: str, b: str) -> bool:
        return (a, b) in self.sub.compat or (a, b) in self.observed

    def undeclared_pairs(self, state: dict[str, str]) -> frozenset[tuple[str, str]]:
        """Pairs in a state that only an UNDECLARED edge allows (memoized per state: the search asks often)."""
        key = tuple(sorted(state.values()))  # a release name names its product: the state, in a tenth of the memory
        hit = self._undeclared_memo.get(key)
        if hit is None:
            out = set()
            for p, a in state.items():
                for q in self.sub.requires.get(a, {}):
                    b = state.get(q)
                    if b is not None and not self.declared_ok(a, b) and (a, b) in self.sub.undeclared:
                        out.add((a, b))
            hit = frozenset(out)
            if len(self._undeclared_memo) >= UNDECLARED_MEMO_MAX:
                self._undeclared_memo.clear()
            self._undeclared_memo[key] = hit
        return hit

    def broken_edges(self, state: dict[str, str], touched: set[str] | None = None) -> list[tuple[str, str]]:
        """(release, other) pairs whose REQUIRES edge is not met. Only edges touching `touched` if given."""
        out = []
        for p, a in state.items():
            for q in self.sub.requires.get(a, {}):
                b = state.get(q)
                if b is None:
                    continue
                if touched is not None and p not in touched and q not in touched:
                    continue
                if not self.pair_ok(a, b):
                    out.append((a, b))
        return out

    def ships_ok(self, state: dict[str, str], track: set[str]) -> bool:
        os_rel = state.get(self.os_product) if self.os_product else None
        if not os_rel or self.os_product not in track:
            return True
        shipped = self.sub.ships.get(os_rel, {})
        for p, a in state.items():
            if self.provided.get(p) == "os" and p not in OS_PRODUCTS and a not in shipped.get(p, []):
                if os_rel == self.start.get(self.os_product) and a == self.start.get(p):
                    continue  # the OS and runtime the stack runs today count as a working pair
                return False
        return True

    def universe(self, os_rel: str | None, rel: str) -> bool:
        """Does this OS release ship this release in universe (community-maintained, not covered by the OS's support)?"""
        info = self.sub.ship_info.get((os_rel, rel)) if os_rel else None
        return bool(info) and info.get("component") == "universe"

    def effective_eol(self, state: dict[str, str], p: str) -> dt.date | None:
        eol = self.rel(state[p])["eol"]
        if eol is None:
            return None
        if self.provided.get(p) == "os" and self.os_product in state and p not in OS_PRODUCTS \
                and not self.universe(state[self.os_product], state[p]):
            os_eol = self.rel(state[self.os_product])["eol"]
            if os_eol and os_eol > eol:
                return os_eol
        return eol

    def unmet(self, state: dict[str, str], products: set[str] | None = None) -> list[str]:
        out = []
        for p in state:
            if products is not None and p not in products:
                continue
            eol = self.effective_eol(state, p)
            if eol is not None and eol <= self.until and (p not in self.best_eol or eol < self.best_eol[p]):
                out.append(p)
            elif p in self.targets and _v(self.rel(state[p])["cycle"]) < _v(self.targets[p]):
                out.append(p)
            elif p in self.sub.replaced:
                out.append(p)
        return out

    def anchored(self, p: str) -> bool:
        rs = self.sub.by_product.get(p)
        return bool(rs) and self.rel(rs[0])["kind"] in ANCHOR_KINDS

    def _major(self, r: str) -> int | None:
        """A release's major version; None for calendar versions (certifi 2026: a year, not a promise about the API)."""
        m = re.match(r"\d+", self.rel(r)["cycle"] or "") if r in self.sub.releases else None
        return int(m.group(0)) if m and int(m.group(0)) < 1990 else None

    def _held(self, p: str, a: str, newest_first: list[str]) -> list[str]:
        """A library's end-state releases in preference order: in the strict search, the newest of its own major first,
        then the rest, newest first. searx/searx@v1.0.0 moved lxml 4.6 → 6.2, which its code can't import, while lxml
        4.9 is declared with the Python the plan ends on: a library crosses a major only when its own has no release
        for the goal's stack. Relaxed (undeclared pairs allowed) and for anything but a library: as it was."""
        if self.relaxed or not self._holdable(p, a):
            return newest_first
        major = self._major(a)
        own = [r for r in newest_first if major is not None and self._major(r) == major]
        return own + [r for r in newest_first if r not in own] if own else newest_first

    def _holdable(self, p: str, a: str) -> bool:
        """A library or tool, released on its own line (not stepwise, not replaced), that the rule may keep in its major."""
        return not (self.anchored(p) or self.stepwise(p) or p in self.sub.replaced or a not in self.sub.releases
                    or self.rel(a)["kind"] not in ("library", "tool"))

    def _caps(self, start: dict[str, str], goal: dict[str, str]) -> dict[str, str]:
        """Upper bounds for the search: each library the strict end state keeps in its major, where a later major
        exists, at its end-state release (searx's lxml at 4.9, not 6.2)."""
        out = {}
        for p, r in goal.items():
            a = start.get(p)
            rs = self.sub.by_product.get(p, [])
            if a not in rs or r not in rs or not self._holdable(p, a):
                continue
            major = self._major(a)
            if major is not None and self._major(r) == major and \
                    any((self._major(x) or 0) > major for x in rs[rs.index(a) + 1:]):
                out[p] = r
        return out

    def heuristic(self, state: dict[str, str], products: set[str]) -> int:
        """Admissible: components that must still move at least once (the OS and what it provides count once)."""
        must, os_group = self._must(state, products)
        h = len(must) + (1 if os_group else 0) + self._trap_bonus(state, products, must) + self._breaking_bound(state, products)
        return self._heuristic_rest(state, products, h)

    def _must(self, state: dict[str, str], products: set[str]) -> tuple[set[str], set[str]]:
        """Components that must still move: unmet ones, those short of their target, libraries that can't run with a
        target release; OS-provided ones separately (they move together, with the OS)."""
        unmet = self.unmet(state, products)
        os_group = {p for p in unmet if p in OS_PRODUCTS or self.provided.get(p) == "os"}
        must = {p for p in unmet if p not in os_group}
        if self.target:
            for p, t in self.target.items():
                if p in products and p in state and state[p] != t:
                    if p in OS_PRODUCTS or self.provided.get(p) == "os":
                        os_group.add(p)
                    else:
                        must.add(p)
            # A library that cannot run with a target release has to move too
            for p, a in state.items():
                if p not in products or p in self.target or p in must:
                    continue
                for q, t in self.target.items():
                    if q in state and ((q in self.sub.requires.get(a, {}) and not self.pair_ok(a, t)) or
                                       (p in self.sub.requires.get(t, {}) and not self.pair_ok(t, a))):
                        must.add(p)
                        break
        return must, os_group

    def _heuristic_rest(self, state: dict[str, str], products: set[str], h: float) -> float:
        # Release lines that must be passed one at a time each take a move of their own
        for p, t in (self.target or {}).items():
            if p in products and p in state and state[p] != t and (p in OS_PRODUCTS or self.stepwise(p)):
                rs = self.sub.by_product.get(p, [])
                if state[p] in rs and t in rs:
                    h += max(0, rs.index(t) - rs.index(state[p]) - 1)
        if self.need_undeclared and not self.undeclared_pairs(state):
            h += UNDECLARED_COST  # no declared end state exists, so some move must add an undeclared pair
        return h

    def _breaking_bound(self, state: dict[str, str], products: set[str]) -> float:
        """Breaking releases every remaining path must cross, as cost (admissible): a product with a target crosses all
        those up to it; a library at least as few as its least-breaking release that runs with every target."""
        if not self.target:
            return 0.0
        total = 0
        for p, t in self.target.items():
            if p in products and p in state and state[p] != t:
                total += len(self.breaks(state[p], t))
        tkey = tuple(sorted(self.target.items()))
        for p, a in state.items():
            if p not in products or p in self.target or self.anchored(p):
                continue
            key = ("brk", self.relaxed, p, a, tkey)
            hit = self._fits_memo.get(key)
            if hit is None:
                rs = self.sub.by_product.get(p, [])
                best = None
                for r in (rs[rs.index(a):] if a in rs else []):
                    ok = all((self.pair_ok(r, t) or q not in self.sub.requires.get(r, {})) and
                             (self.pair_ok(t, r) or p not in self.sub.requires.get(t, {}))
                             for q, t in self.target.items() if q in state)
                    if ok:
                        n = len(self.breaks(a, r)) if r != a else 0
                        best = n if best is None else min(best, n)
                        if best == 0:
                            break
                hit = best or 0
                self._fits_memo[key] = hit
            total += hit
        return BREAKING_COST * total

    def _trap_bonus(self, state: dict[str, str], products: set[str], must: set[str]) -> float:
        """Unavoidable lockstep moves still ahead, as extra cost (keeps the heuristic admissible).

        For a product P moving to its target, and a library L that requires P: if no chain of P's allowed
        moves from its current release to the target has, at every hop, one L release supporting both
        ends, then L must change in the same deploy as P at some hop: a lockstep costing LOCKSTEP_COST.
        """
        if not self.target:
            return 0.0
        bonus = 0.0
        for p, t in self.target.items():
            if p not in products or p not in state or state[p] == t or p in OS_PRODUCTS or self.provided.get(p) == "os":
                continue
            for lib in self.partners.get(p, ()):
                if lib not in state or lib not in products or self.anchored(lib) or lib in self.sub.replaced:
                    continue
                if not self._crossable(p, state[p], t, lib):
                    bonus += LOCKSTEP_COST - (1 if lib in must else 0)
        return bonus

    def _crossable(self, p: str, a: str, t: str, lib: str) -> bool:
        key = ("cross", self.relaxed, p, a, t, lib)
        hit = self._fits_memo.get(key)
        if hit is not None:
            return hit
        libs = self.sub.by_product.get(lib, [])

        def bridged(x: str, y: str) -> bool:
            need_x = any(p in self.sub.requires.get(r, {}) for r in libs)
            if not need_x:
                return True
            return any((self.pair_ok(r, x) or p not in self.sub.requires.get(r, {})) and
                       (self.pair_ok(r, y) or p not in self.sub.requires.get(r, {})) for r in libs)

        rs = self.sub.by_product.get(p, [])
        seen, todo = {a}, [a]
        hit = False
        while todo:
            x = todo.pop()
            if x == t:
                hit = True
                break
            later = rs[rs.index(x) + 1:]
            if self.stepwise(p):
                later = later[:1]
            for y in later:
                if rs.index(y) <= rs.index(t) and y not in seen and bridged(x, y):
                    seen.add(y)
                    todo.append(y)
        self._fits_memo[key] = hit
        return hit

    def staleness(self, state: dict[str, str]) -> int:
        """Tie-breaker: libraries and tools prefer their newest release; OS, runtimes,
        databases and frameworks prefer the smallest jump from where the stack started."""
        total = 0
        for p, a in state.items():
            rs = self.sub.by_product.get(p, [])
            if a not in rs:
                continue
            if self.rel(a)["kind"] in ("library", "tool"):
                total += len(rs) - 1 - rs.index(a)
            elif p in self.start and self.start[p] in rs:
                total += rs.index(a) - rs.index(self.start[p])
        return total

    # ------------------------------------------------------------------ tracks

    def tracks(self) -> list[set[str]]:
        """Group stack products that share edges; each group is planned on its own."""
        products = set(self.start)
        adj = {p: set() for p in products}
        for p in products:
            rep = self.sub.replaced.get(p)
            for rel in self.sub.by_product.get(p, []):
                for q in self.sub.requires.get(rel, {}):
                    if q in products:
                        adj[p].add(q)
                        adj[q].add(p)
            if rep:
                for rel in self.sub.by_product.get(rep["replacement"], []):
                    for q in self.sub.requires.get(rel, {}):
                        if q in products:
                            adj[p].add(q)
                            adj[q].add(p)
            if self.provided.get(p) == "os" and self.os_product:
                adj[p].add(self.os_product)
                adj[self.os_product].add(p)
        seen, groups = set(), []
        order = sorted(products, key=lambda p: (p not in OS_PRODUCTS, p))
        for p in order:
            if p in seen:
                continue
            group, todo = set(), [p]
            while todo:
                x = todo.pop()
                if x in group:
                    continue
                group.add(x)
                todo.extend(adj[x] - group)
            seen |= group
            groups.append(group)
        # the server first (OS, Python, databases, frameworks), so it gets the budget before the frontend build
        server = lambda g: any(p in OS_PRODUCTS or p == "python" or self.kind(p) in ("database", "framework") for p in g)
        return sorted(groups, key=lambda g: not server(g))

    # ------------------------------------------------------------------ moves

    def _later(self, p: str, a: str) -> list[str]:
        rs = self.sub.by_product.get(p, [])
        if a not in rs:
            return []
        later = rs[rs.index(a) + 1:]
        t = self.target.get(p) if self.target else None
        if t in rs:
            later = [b for b in later if rs.index(b) <= rs.index(t)]
        c = self.cap.get(p)
        if c in rs:
            later = [b for b in later if rs.index(b) <= rs.index(c)]
        if self.stepwise(p):
            return later[:1]
        return later

    def majors_crossed(self, a: str, b: str) -> list[int]:
        """Major versions a library move crosses that breaking.yml says nothing about. A new major may break the API
        (semver), so the step is flagged TEST. Not for runtimes, databases and OS releases (their own release lines),
        nor calendar versions (certifi 2019: a year, not a promise about the API)."""
        if a not in self.sub.releases or self.kind(self.product(b)) in ("os", "runtime", "database"):
            return []
        lo, hi = (re.match(r"\d+", self.rel(x)["cycle"]) for x in (a, b))
        if not lo or not hi or int(hi.group(0)) >= 1990:
            return []
        covered = {int(re.match(r"\d+", self.rel(r)["cycle"]).group(0)) for r in self.breaks(a, b)}
        # only majors with releases (django-allauth went from 0.63 to 64.0: it crosses 64 and 65, not 1 to 65)
        rs = self.sub.by_product.get(self.product(b), [])
        crossed = rs[rs.index(a) + 1 if a in rs else 0: rs.index(b) + 1] if b in rs else [b]
        exist = {int(m.group(0)) for m in (re.match(r"\d+", self.rel(r)["cycle"]) for r in crossed) if m}
        return [m for m in range(int(lo.group(0)) + 1, int(hi.group(0)) + 1) if m in exist and m not in covered]

    def breaks(self, a: str, b: str) -> list[str]:
        """Breaking releases crossed by moving a -> b (same product): those after a, up to and including b."""
        key = (a, b)
        hit = self._breaks_memo.get(key)
        if hit is None:
            p = self.product(b)
            rs = self.sub.by_product.get(p, [])
            hit = []
            if self.product(a) == p and b in rs:
                lo = rs.index(a) if a in rs else -1
                hit = [r for r in rs[lo + 1: rs.index(b) + 1] if self.rel(r).get("breaking")]
            self._breaks_memo[key] = hit
        return hit

    def stepwise(self, p: str) -> bool:
        """Does this product's own documentation ask for one release line at a time?"""
        return self.step_releases and (self.sub.paths.get(p) or {}).get("path") == "feature"

    def _fits(self, state: dict[str, str], p: str, b: str) -> bool:
        """Would release b of product p keep every edge it touches? Memoized on its partners' releases."""
        plist = self._partner_list.get(p)
        if plist is None:
            plist = self._partner_list[p] = tuple(sorted(q for q in self.partners.get(p, ()) if q != p))
        key = (self.relaxed, b, tuple(state.get(q) for q in plist))
        hit = self._fits_memo.get(key)
        if hit is None:
            hit = True
            reqs = self.sub.requires.get(b, {})
            for q in plist:
                c = state.get(q)
                if c is None:
                    continue
                if (q in reqs and not self.pair_ok(b, c)) or (p in self.sub.requires.get(c, {}) and not self.pair_ok(c, b)):
                    hit = False
                    break
            self._fits_memo[key] = hit
        return hit

    def _touched_ok(self, state: dict[str, str], touched: set[str]) -> bool:
        return all(self._fits(state, p, state[p]) for p in touched if p in state)

    def _candidates(self, state: dict[str, str], p: str, a: str) -> list[str]:
        """A few useful targets for bumping p: the newest release that fits now, and the newest overall.

        Memoized within one search on what they depend on: p's release, its partners' releases, and (in the faster
        search) where the stepwise targets stand."""
        plist = self._partner_list.get(p)
        if plist is None:
            plist = self._partner_list[p] = tuple(sorted(q for q in self.partners.get(p, ()) if q != p))
        key = (p, a, tuple(state.get(q) for q in plist),
               tuple(state.get(q) for q in self._target_keys) if self.prune else None)
        hit = self._cand_memo.get(key)
        if hit is None:
            hit = self._cand_memo[key] = tuple(self._candidates_uncached(state, p, a))
        return list(hit)

    def _candidates_uncached(self, state: dict[str, str], p: str, a: str) -> list[str]:
        later = self._later(p, a)
        if not later:
            return []
        if self.stepwise(p):
            return later  # just the next release line
        picks = []
        # Scan from each end only as far as needed (django-allauth has 57 release lines): the same picks as filtering
        # every later release, in the same order
        fits = lambda b: self._fits(state, p, b)
        newest_fit = next((b for b in reversed(later) if fits(b)), None)
        if newest_fit is not None:
            if self.prune:
                # the faster search looks one step ahead: prefer a release that also runs with the next stepping stone
                # of a stepwise target it depends on (Django 4.0), so the library doesn't overshoot and block that step
                ahead = next((b for b in reversed(later) if fits(b) and self._runs_with_next(state, p, b)), None)
                if ahead is not None:
                    picks.append(ahead)
            if newest_fit not in picks:
                picks.append(newest_fit)
            oldest_fit = next(b for b in later if fits(b))
            if oldest_fit not in picks:
                picks.append(oldest_fit)
            # the newest that fits without crossing a breaking release
            calm = next((b for b in reversed(later) if not self.breaks(a, b) and fits(b)), None)
            if calm is not None and calm not in picks:
                picks.append(calm)
        if later[-1] not in picks:
            picks.append(later[-1])
        # The smallest jump that meets the goal date (matters for runtimes and databases)
        for b in later:
            eol = self.rel(b)["eol"]
            if eol is None or eol > self.until:
                if b not in picks:
                    picks.append(b)
                break
        return picks

    def _repair(self, state: dict[str, str], fixed: set[str], track: set[str]):
        """Bump components that break edges with the fixed ones to the oldest release that fits: a rider moves as little
        as the deploy needs, the bridge principle for every package (greyli/albumy: Flask 2.0 with Werkzeug 2.0 and
        Jinja2 3.0, not 2.1 and 3.1, which no longer have what its Flask extensions import).

        When no release fits every partner, take one that fits the components already moving in this deploy (fewest
        new conflicts, oldest on ties) and repair what it breaks in turn: Flask 2.0 needs Werkzeug 2 and itsdangerous 2
        in the same deploy, and an old flask-restx then has to move too. Returns (new state, extra moves) or None.
        """
        state = dict(state)
        extra = []
        for _ in range(len(track)):
            broken = self.broken_edges(state, fixed)
            if not broken:
                return state, extra
            # Pick a component outside `fixed` to move
            culprits = []
            for a, b in broken:
                pa, pb = self.product(a), self.product(b)
                for p in (pa, pb):
                    # runtimes and databases move in steps of their own, never as a library's lockstep rider
                    if (p not in fixed and p in track and p not in OS_PRODUCTS and self.provided.get(p) != "os"
                            and self.kind(p) not in ("runtime", "database")):
                        culprits.append(p)
            if not culprits:
                return None
            p = culprits[0]
            cur = state[p]
            later = self._later(p, cur)
            options = [b for b in later if self._fits(state, p, b)]
            if options:
                pick = options[0]  # the oldest that fits: a rider moves as little as the deploy needs (bridge releases)
            else:
                cand = [b for b in later if self._conflicts(state, p, b, fixed) == 0]
                if not cand:
                    return None
                pick = min(cand, key=lambda b: self._conflicts(state, p, b))
            state[p] = pick
            extra.append((cur, pick))
            fixed = fixed | {p}
        return None

    def _conflicts(self, state: dict[str, str], p: str, b: str, among: set[str] | None = None) -> int:
        """Partners (only those in `among`, if given) whose current release can't run next to release b of p."""
        n = 0
        reqs = self.sub.requires.get(b, {})
        for q in self.partners.get(p, ()):
            c = state.get(q)
            if q == p or c is None or (among is not None and q not in among):
                continue
            if (q in reqs and not self.pair_ok(b, c)) or (p in self.sub.requires.get(c, {}) and not self.pair_ok(c, b)):
                n += 1
        return n

    def moves(self, state: dict[str, str], track: set[str]):
        # A weighted search moves only components that must move (a library that runs with every target release
        # only multiplies the orders to try); lockstep repairs can still carry any library along
        movable = None
        if self.prune and self.target:
            must, _ = self._must(state, track)
            movable = must | {p for p in track if self.anchored(p)} | set(self.sub.replaced)
            if len(track) >= BATCH_MIN_TRACK:
                yield from self._batch(state, track, must)
        for p in sorted(track):
            a = state.get(p)
            if a is None or (movable is not None and p not in movable and p not in OS_PRODUCTS):
                continue
            if p in OS_PRODUCTS:
                nxt = self.sub.next_of.get(a)
                if not nxt or (self.target and p in self.target and a == self.target[p]):
                    continue
                new = dict(state)
                new[p] = nxt
                moved = [(a, nxt)]
                shipped = self.sub.ships.get(nxt, {})
                ok = True
                for q in sorted(track):
                    if self.provided.get(q) == "os" and q not in OS_PRODUCTS and q in state:
                        cur = _v(self.rel(state[q])["cycle"])
                        options = sorted((o for o in shipped.get(q, []) if _v(self.rel(o)["cycle"]) >= cur),
                                         key=lambda n: _v(self.rel(n)["cycle"]))
                        if not options:
                            ok = False
                            break
                        if options[0] != state[q]:
                            new[q] = options[0]
                            moved.append((state[q], options[0]))
                if not ok:
                    continue
                inherent = {self.product(b) for _, b in moved}
                yield from self._finish("os-upgrade", moved, new, inherent, track, state)
                continue
            if self.provided.get(p) == "os":
                continue  # moves only with its OS
            for b in self._candidates(state, p, a):
                new = dict(state)
                new[p] = b
                yield from self._finish("upgrade", [(a, b)], new, {p}, track, state)
            rep = self.sub.replaced.get(p)
            if rep and rep["replacement"] not in state:
                q = rep["replacement"]
                options = self.sub.by_product.get(q, [])
                base = dict(state)
                del base[p]
                fitting = [b for b in options if self._fits(base, q, b)]
                picks = list(dict.fromkeys(([fitting[-1]] if fitting else []) + options[-1:]))
                for b in picks:
                    new = dict(state)
                    del new[p]
                    new[q] = b
                    yield from self._finish("replace", [(a, b)], new, {q}, track | {q}, state)

    def _runs_with_next(self, state: dict[str, str], p: str, b: str) -> bool:
        """Does release b of p run with the next release on the path of each stepwise or OS target it shares an edge with?"""
        for q, t in self.target.items():
            if q == p or q not in state or state[q] == t or not (self.stepwise(q) or q in OS_PRODUCTS):
                continue
            rs = self.sub.by_product.get(q, [])
            if state[q] not in rs or q not in self.partners.get(p, ()):
                continue
            nxt = rs[rs.index(state[q]) + 1]
            if (q in self.sub.requires.get(b, {}) and not self.pair_ok(b, nxt)) or \
                    (p in self.sub.requires.get(nxt, {}) and not self.pair_ok(nxt, b)):
                return False
        return True

    def _batch(self, state: dict[str, str], track: set[str], must: set[str]):
        """One deploy that upgrades every must-move library with a release that fits the stack as it is (the newest
        such release, short of a breaking one when possible); bumps that clash with each other are dropped."""
        bumps = {}
        for p in sorted(must):
            if self.anchored(p) or p in OS_PRODUCTS or self.provided.get(p) == "os" or p in self.sub.replaced:
                continue
            fitting = [b for b in self._later(p, state[p]) if self._fits(state, p, b)]
            fitting = [b for b in fitting if self._runs_with_next(state, p, b)] or fitting
            calm = [b for b in fitting if not self.breaks(state[p], b)]
            if fitting:
                bumps[p] = (calm or fitting)[-1]
        while len(bumps) >= 2:
            new = {**state, **bumps}
            clash = sorted({self.product(x) for e in self.broken_edges(new, set(bumps)) for x in e} & set(bumps))
            if not clash:
                moved = [(state[p], bumps[p]) for p in sorted(bumps)]
                yield ("upgrade", moved, new, 1.0 + BATCH_COST * (len(moved) - 1) + self.risk_scale * (
                    self._undeclared_cost(state, new) + self._breaking_cost(moved)), len(moved))
                return
            del bumps[clash[-1]]

    def _finish(self, action, moved, new, fixed, track, prev):
        if not self.ships_ok(new, track):
            return
        if self._touched_ok(new, fixed):
            risk = self._undeclared_cost(prev, new) + self._breaking_cost(moved)
            yield action, moved, new, 1.0 + self.risk_scale * risk, len(moved)
            return
        repaired = self._repair(new, fixed, track)
        if repaired is None:
            return
        state, extra = repaired
        if self.broken_edges(state):
            return
        # Risk costs scale with a weighted search's weight; the lockstep cost doesn't, or an unavoidable lockstep
        # (Flask 2.0 with Werkzeug 2 and itsdangerous 2) would look worse than exploring every other order. Except
        # when a runtime or database leads: it should move alone, a release at a time, while bridges exist
        lead = self.kind(self.product(moved[0][1])) in ("runtime", "database")
        cost = (1.0 + LOCKSTEP_COST * len(extra) * (self.risk_scale if lead else 1.0) +
                self.risk_scale * (self._undeclared_cost(prev, state) + self._breaking_cost(moved + extra)))
        yield ("lockstep" if action == "upgrade" else action), moved + extra, state, cost, len(moved)

    def _breaking_cost(self, moved: list[tuple[str, str]]) -> float:
        return BREAKING_COST * sum(len(self.breaks(a, b)) for a, b in moved)

    def _undeclared_cost(self, prev: dict[str, str], new: dict[str, str]) -> float:
        if not self.relaxed or not self.sub.undeclared:
            return 0.0
        return UNDECLARED_COST * len(self.undeclared_pairs(new) - self.undeclared_pairs(prev))

    # ------------------------------------------------------------------ search

    def goal_feasible(self, start: dict[str, str], track: set[str]) -> bool:
        return self.goal_target(start, track) is not None

    def goal_target(self, start: dict[str, str], track: set[str]) -> dict[str, str] | None:
        """An end state for this track that meets the goal under the current edge rules, or None.

        A small constraint search over end states only (no ordering). Lifecycle components prefer the
        smallest jump, libraries the newest release. It decides whether the plan needs UNDECLARED edges,
        and its lifecycle choices become the search's targets.
        """
        products = sorted(p for p in track if p in start)
        os_p = self.os_product if self.os_product in products else None
        os_options = [None]
        if os_p:
            rs = self.sub.by_product.get(os_p, [])
            os_options = [r for r in rs[rs.index(start[os_p]):]] if start[os_p] in rs else [start[os_p]]
        for os_rel in os_options:
            if os_p and self.unmet({os_p: os_rel}, {os_p}):
                continue  # this OS release is itself past end of life by the goal date
            domains: dict[str, list[str]] = {}
            for p in products:
                if p == os_p:
                    domains[p] = [os_rel]
                    continue
                rs = self.sub.by_product.get(p, [])
                later = rs[rs.index(start[p]):] if start[p] in rs else [start[p]]
                if p in self.sub.replaced:
                    later = self.sub.by_product.get(self.sub.replaced[p]["replacement"], [])
                if self.provided.get(p) == "os" and os_rel:
                    later = [r for r in later if r in self.sub.ships.get(os_rel, {}).get(p, [])]
                trial_os = {os_p: os_rel} if os_p else {}
                ok = [r for r in later if not self.unmet({**trial_os, **{self.product(r): r}}, {self.product(r)})]
                # preference order, tried first to last; a library its own major's releases first (_held)
                domains[p] = ok if self.anchored(p) else self._held(p, start[p], list(reversed(ok)))
            if any(not d for d in domains.values()):
                continue
            order = sorted(domains, key=lambda p: (not self.anchored(p), len(domains[p]), p))
            chosen: dict[str, str] = {}
            if self._assign(order, domains, chosen):
                return chosen
        return None

    def _assign(self, order: list[str], domains: dict[str, list[str]], chosen: dict[str, str]) -> bool:
        """Backtracking with forward checking: each choice prunes the later products' domains to what runs with it,
        and a branch stops as soon as one empties. With the same order it finds the same first assignment as plain
        backtracking (web/planner.js does that), only sooner: 25 s -> under a second on a 20-package Flask app."""
        memo: dict = {}

        def compatible(r: str, c: str) -> bool:
            hit = memo.get((r, c))
            if hit is None:
                hit = memo[(r, c)] = (self.pair_ok(r, c) or self.product(c) not in self.sub.requires.get(r, {})) and \
                    (self.pair_ok(c, r) or self.product(r) not in self.sub.requires.get(c, {}))
            return hit
        live = {p: [r for r in domains[p] if all(compatible(r, c) for c in chosen.values())] for p in order[len(chosen):]}

        def fc(i: int) -> bool:
            if i == len(order):
                return True
            p = order[i]
            for r in live[p]:
                pruned = {}
                for q in order[i + 1:]:
                    keep = [x for x in live[q] if compatible(r, x)]
                    if not keep:
                        break
                    pruned[q] = keep
                else:
                    chosen[p] = r
                    saved = {q: live[q] for q in pruned}
                    live.update(pruned)
                    if fc(i + 1):
                        return True
                    live.update(saved)
                    del chosen[p]
            return False
        return fc(len(chosen))

    def _search_track(self, start: dict[str, str], track: set[str], max_states: int, weight: float = 1.0,
                      max_work: int | None = None):
        max_work = MAX_SUCCESSORS if max_work is None else max_work
        # A weighted search scales the heuristic; scale the risk costs (undeclared pairs, breaking releases) the same
        # way, so it still prefers a few more deploys over a riskier one
        self.risk_scale = weight
        self.prune = weight > 1.0
        self._cand_memo: dict = {}  # target, rules and weight are fixed for this search
        self._target_keys = tuple(sorted(self.target or {}))
        try:
            return self._a_star(start, track, max_states, weight, max_work)
        finally:
            self.risk_scale = 1.0
            self.prune = False

    def _a_star(self, start: dict[str, str], track: set[str], max_states: int, weight: float, max_work: int):
        now = clock.now
        exact_deadline = now() + (EXACT_SECONDS if weight == 1.0 else FAST_SECONDS * self.fast_slices)
        self.too_slow = False
        exact_ceiling = now() + EXACT_MAX_SECONDS
        key = lambda s: tuple(sorted(s.items()))
        counter = itertools.count()
        k0 = key(start)
        open_heap = [(weight * self.heuristic(start, track), self.staleness(start), next(counter), 0.0, k0)]
        came_from: dict[tuple, tuple | None] = {k0: None}
        g_cost = {k0: 0.0}
        explored = 0
        work = 0
        while open_heap:
            f, stale, _, g, k = heapq.heappop(open_heap)
            if g > g_cost.get(k, float("inf")):
                continue
            state = dict(k)
            explored += 1
            clock.tick(clock.STATE_UNITS)
            if not self.unmet(state, track):
                chain = []
                while came_from[k] is not None:
                    prev, action, moved, n_primary = came_from[k]
                    chain.append((action, moved, n_primary, dict(k)))
                    k = prev
                chain.reverse()
                return chain, explored
            if explored > max_states or work > max_work or (explored % 256 == 0 and (
                    now() > self.deadline or (weight == 1.0 and (explored > EXACT_FLOOR or explored < EXACT_SLOW)
                                              and now() > exact_deadline)
                    or (weight == 1.0 and now() > exact_ceiling)
                    or (weight != 1.0 and now() > exact_deadline)
                    or clock.wall() > self.wall_deadline)):
                if clock.wall() > self.wall_deadline:
                    self.wall_cut = self.out_of_time = True
                if now() > self.deadline:
                    self.out_of_time = True
                self.too_slow = weight == 1.0 and explored < EXACT_SLOW
                break
            for action, moved, new, cost, n_primary in self.moves(state, track):
                work += 1
                clock.tick(1)
                nk = key(new)
                ng = g + cost
                if ng < g_cost.get(nk, float("inf")):
                    g_cost[nk] = ng
                    came_from[nk] = (k, action, moved, n_primary)
                    heapq.heappush(open_heap, (ng + weight * self.heuristic(new, track), self.staleness(new), next(counter), ng, nk))
        return None, explored

    def _bridge_gaps(self, state: dict[str, str], track: set[str], target: dict[str, str]) -> set[tuple[str, str]]:
        """(library, product) pairs with no declared bridge on the documented path to the target: a step of a
        stepwise product (Django 4.2 -> 5.0: no django-extensions release declares 5.0), or the runtime jump an OS
        upgrade makes. Undeclared support between those is needed on the way even when the end state doesn't."""
        gaps: set[tuple[str, str]] = set()
        for p, t in sorted(target.items()):
            rs = self.sub.by_product.get(p, [])
            # stepwise products, OS upgrades, and runtimes the app installs (a defusedxml that declares no Python after
            # 3.9 needs undeclared support whichever way Python moves)
            if p not in track or state.get(p) not in rs or t not in rs or not (
                    p in OS_PRODUCTS or self.stepwise(p) or self.kind(p) == "runtime"):
                continue
            path = rs[rs.index(state[p]): rs.index(t) + 1]
            hops = []
            for x, y in zip(path, path[1:]):
                if p in OS_PRODUCTS:
                    for q in sorted(track):
                        if self.provided.get(q) == "os" and q not in OS_PRODUCTS:
                            a, b = self.sub.ships.get(x, {}).get(q), self.sub.ships.get(y, {}).get(q)
                            if a and b:
                                hops.append((q, sorted(a, key=lambda n: _v(self.rel(n)["cycle"]))[0],
                                             sorted(b, key=lambda n: _v(self.rel(n)["cycle"]))[0]))
                else:
                    hops.append((p, x, y))
            for q, a, b in hops:
                for lib in sorted(track):
                    lrs = [r for r in self.sub.by_product.get(lib, []) if q in self.sub.requires.get(r, {})]
                    if lib != q and lrs and not any(self.declared_ok(r, a) and self.declared_ok(r, b) for r in lrs):
                        gaps.add((lib, q))
        return gaps

    def _allow_undeclared(self, allowed: set[tuple[str, str]] | None) -> None:
        if allowed != self.allowed_undeclared:
            self.allowed_undeclared = allowed
            self._fits_memo.clear()

    def search(self, max_states: int = EXACT_STATES, seconds: float = PLAN_SECONDS, fast_states: int = FAST_STATES,
               last_resort: bool = True) -> Plan:
        """seconds, fast_states and last_resort=False make a quick trial (used to pick components to set aside)."""
        self.deadline = clock.now() + seconds
        self.wall_deadline = clock.wall() + clock.WALL_FACTOR * seconds + 30
        self.fast_states = fast_states
        self.last_resort = last_resort
        try:
            return self._search(max_states)
        finally:
            # the memos are caches for this search: a planner kept alive after it (the set-aside trials keep theirs; redash
            # had five at once) holds none of them
            self._undeclared_memo.clear()
            self._fits_memo.clear()

    def _search(self, max_states: int) -> Plan:
        # Entry steps first: versions outside the graph move to their entry release (self.start holds the result)
        true_start = {**self.start, **{p: pseudo for p, pseudo, _ in self.entries}}
        self.blockers = []
        states = [dict(true_start)]
        steps: list[Step] = []
        if self.entry_problems:
            plan = Plan(self.stack.name, self.until, self.targets, true_start, None, [], list(self.entry_problems), 0,
                        notes=list(self.notes))
            return plan
        labels = {p: self._track_label(t) for t in self.tracks() for p in t}
        # grouped by ecosystem, so the merge pass can make the libraries' and tools' move-ins one deploy for each; what
        # other entries need moves in first, a runtime or framework first of all (pythonindia/junction: Django 1.9 moved
        # in last, so its plugins' entry releases, chosen for Django 2.2, ran with 1.9 for two deploys and uv blocked
        # step 1 on the plan's own order)
        for p, pseudo, entry in self._entry_order():
            new = dict(states[-1])
            new[p] = entry
            steps.append(Step(len(steps) + 1, "upgrade", [(pseudo, entry)], track=labels.get(p, ""), unverified=[p]))
            states.append(new)
        state = dict(states[-1])
        explored = 0
        problems = []
        used_relaxed = False
        approximate = False
        open_relaxed = False  # the plan came from the last resort: undeclared support anywhere
        budget_failed = False
        for track in self.tracks():
            if not self.unmet(state, track):
                continue
            chain = None
            strict_goal = None
            strict_spent = False  # the strict searches had an end state and ran out of budget
            for relaxed in (False, True):
                if relaxed and not self.sub.undeclared:
                    break
                self.relaxed = relaxed
                goal = self.goal_target(state, track)
                self.cap = self._caps(state, goal) if goal and not relaxed else {}
                if not relaxed:
                    strict_goal = goal
                if goal is None:
                    continue
                self.need_undeclared = relaxed and strict_goal is None
                # Undeclared support only between the products the end state needs it for; if no plan exists
                # that way, anywhere (a last, weighted search)
                allowed_options: list = [None]
                # also when a strict end state exists but no order for it fit the budget (CTFd on the stricter graph):
                # allowing undeclared pairs anywhere then gives a lazy plan that keeps every library where it is
                if relaxed:
                    need = {(self.product(a), self.product(b)) for a, b in self.undeclared_pairs(goal)}
                    need |= self._bridge_gaps(state, track, {p: r for p, r in goal.items() if self.anchored(p)})
                    allowed_options = [need, None] if need and self.last_resort else [need] if need else [None]
                aim = {p: r for p, r in goal.items() if self.anchored(p)}
                full_deadline = self.deadline
                for i, allowed in enumerate(allowed_options):
                    self._allow_undeclared(allowed)
                    # keep time back for the last resort, so a cut-short plan is still a plan (wger in 30 s)
                    self.deadline = full_deadline - LAST_RESORT_SECONDS if i < len(allowed_options) - 1 else full_deadline
                    # Aim the lifecycle components at the chosen end state: the exact search first; if it runs
                    # out of budget, weighted ones; then an open (untargeted) weighted search.
                    # after strict searches that ran out of budget, the relaxed exact search would too (flask-realworld:
                    # 16 s for nothing); the faster one finds the plan
                    attempts = [(aim, max_states, 1.0, MAX_SUCCESSORS)] if i == 0 and not strict_spent else []
                    attempts += [(aim, self.fast_states, w, FAST_SUCCESSORS) for w in FAST_WEIGHTS]
                    attempts += [({}, self.fast_states, FAST_WEIGHTS[-1], FAST_SUCCESSORS)]
                    self.fast_slices = 1
                    for target, n_states, weight, work in attempts:
                        if self.fast_slices > 1 and weight == FAST_WEIGHTS[0] and target:
                            continue  # the exact search was too slow to finish: so would this one be; give its time on
                        self.target = target
                        chain, n = self._search_track(state, track, n_states, weight, work)
                        explored += n
                        if chain is not None:
                            approximate = approximate or weight != 1.0
                            if weight != 1.0:  # a faster search's plan: break up its oversized lockstep steps
                                chain = self._split_chain(state, chain)
                            break
                        if weight == 1.0 and self.too_slow:
                            # knboard: 350 states/s; the greedier searches need about 6,000 (bakerydemo's cold scan:
                            # the untargeted one finds its plan only with the doubled slice too)
                            self.fast_slices = 2
                    self.fast_slices = 1
                    if chain is not None:
                        open_relaxed = open_relaxed or (allowed is None and len(allowed_options) > 1)
                        break
                self._allow_undeclared(None)
                self.deadline = full_deadline
                self.target = {}
                self.cap = {}
                self.need_undeclared = False
                if chain is not None:
                    used_relaxed = used_relaxed or relaxed
                    break
                strict_spent = strict_spent or not relaxed
            if chain is None:
                if strict_goal is not None or goal is not None:
                    budget_failed = True
                    problems.append(f"A compatible end state exists for these {len(track)} components, but the search ran "
                                    f"out of budget before finding an order of deploys: {', '.join(sorted(track))}. Plan "
                                    "fewer at a time: a lockstep.yml can `exclude:` pins you don't need planned, such as "
                                    "transitive ones from pip-compile.")
                else:
                    problems.extend(self._diagnose(state, track))
                continue
            label = self._track_label(track)
            for action, moved, n_primary, new in chain:
                steps.append(Step(len(steps) + 1, action, moved, track=label, n_primary=n_primary))
                state = new
                states.append(dict(state))
        self.relaxed = used_relaxed  # explain with the rules the plan was found under
        steps, states = self._merge(steps, states)
        steps, states = self._cap(steps, states)
        plan = Plan(self.stack.name, self.until, self.targets, true_start,
                    state if not problems else None, steps, problems, explored, notes=list(self.notes))
        plan.struggled = open_relaxed or budget_failed
        plan.out_of_time = self.out_of_time
        plan.wall_cut = self.wall_cut
        plan.planner, plan.states, plan.flags = self, states, (approximate, open_relaxed)
        plan.blockers = list(self.blockers)  # (release, product, spec): no release of it runs on a line the goal needs
        return self._wrap_up(plan)

    def insert_removals(self, plan: Plan, removals: list[tuple[int, str, str, list[str]]]) -> None:
        """Insert a "replace or remove X first" deploy before step n for each (n, package, summary, why), then explain
        the plan again so every step number in it is right."""
        states = plan.states
        for n, pkg, summary, why in sorted(removals, key=lambda r: -r[0]):
            i = n - 1
            plan.steps.insert(i, Step(0, "remove", [], track=plan.steps[i].track if i < len(plan.steps) else "",
                                      summary=summary, why=list(why), removes=[pkg]))
            states.insert(i + 1, dict(states[i]))
        for k, s in enumerate(plan.steps, 1):
            s.n = k
            if s.action != "remove":
                s.summary, s.why, s.safe, s.because, s.breaking, s.major, s.unchecked = "", [], [], [], [], [], []
                s.untested = []
        self._wrap_up(plan)

    def _wrap_up(self, plan: Plan) -> Plan:
        """Explain each step and add the plan's notes (again, after insert_removals: the old notes are replaced)."""
        approximate, open_relaxed = plan.flags
        old = getattr(plan, "finish_notes", [])
        at = next((k for k, x in enumerate(plan.notes) if x in old), len(plan.notes))
        rest = [x for x in plan.notes if x not in old]
        plan.notes = rest[:at]
        tail = rest[at:]
        self._explain(plan, plan.states)
        before = len(plan.notes)
        if approximate:
            plan.notes.append("The shortest-plan search ran out of budget on this stack, so this plan comes from a faster "
                              "search: every deploy is still checked, but a plan with fewer deploys may exist.")
        if open_relaxed:
            plan.notes.append("No order that keeps the libraries on releases declaring what they run with fit in the search budget, so this plan comes from the last-resort search, which allows undeclared support anywhere: it leaves libraries where they are and flags each step TEST. A better plan probably upgrades them; plan fewer components at a time (`exclude:` in a lockstep.yml) so the full search can finish.")
        for s in plan.steps:
            if s.unverified:
                plan.notes.append(f"{', '.join(self.title(a) for a, _ in s.moves)} "
                                  f"{'is' if len(s.moves) == 1 else 'are'} older than the graph covers, so step {s.n} moves "
                                  f"{'it' if len(s.moves) == 1 else 'each'} to the graph's oldest release that fits: that step is "
                                  "UNVERIFIED (test it by hand).")
        breaking = [s for s in plan.steps if s.breaking]
        if breaking:
            names = list(dict.fromkeys(self.title(x["release"]) for s in breaking for x in s.breaking))
            which = f"Step {breaking[0].n} crosses" if len(breaking) == 1 else f"Steps {', '.join(str(s.n) for s in breaking)} cross"
            plan.notes.append(f"{which} breaking releases ({', '.join(names)}). The packages declare those versions "
                              "compatible, but your code may have to change: follow the linked migration notes and test "
                              f"{'that step' if len(breaking) == 1 else 'those steps'}.")
        major = [s for s in plan.steps if s.major]
        if major:
            names = list(dict.fromkeys(self.title(x["release"]) for s in major for x in s.major))
            which = f"Step {major[0].n} crosses" if len(major) == 1 else f"Steps {', '.join(str(s.n) for s in major)} cross"
            plan.notes.append(f"{which} major versions with no migration notes in the graph ({', '.join(names)}): flagged "
                              "MAJOR; read their changelogs.")
        untested = [s for s in plan.steps if s.untested]
        if untested:
            pairs = sorted({f"{self.exact(a)} with {self.title(b)}" for s in untested for a, b in s.untested})
            which = (f"Step {untested[0].n} relies" if len(untested) == 1
                     else f"Steps {', '.join(str(s.n) for s in untested)} rely")
            plan.notes.append(f"No fully declared plan exists. {which} on {len(pairs)} pair{'s' if len(pairs) > 1 else ''} "
                              f"no release declares: {'; '.join(pairs)}. Test {'it' if len(untested) == 1 else 'them'}, "
                              "or replace the package.")
        plan.finish_notes = plan.notes[before:]
        plan.notes += tail
        return plan

    def _plain(self, s: Step, before: dict[str, str], after: dict[str, str]) -> bool | str:
        """A step that only upgrades libraries or tools: no OS, runtime, database or framework, no lockstep, no breaking
        release, no new undeclared pair. "unverified": the same, but moving in from releases older than the graph covers
        (nothing is known about those either way, so they merge only with each other, into one UNVERIFIED deploy)."""
        if s.action != "upgrade" or s.n_primary < len(s.moves):
            return False
        if s.unverified:
            return "unverified" if all(self.kind(self.product(b)) in ("library", "tool") and self.product(b) not in OS_PRODUCTS
                                       and not self.breaks(a, b) for a, b in s.moves) else False
        for a, b in s.moves:
            p = self.product(b)
            if p in OS_PRODUCTS or self.kind(p) not in ("library", "tool") or self.breaks(a, b):
                return False
        return not (self.undeclared_pairs(after) - self.undeclared_pairs(before))

    def _entry_order(self) -> list[tuple[str, str, str]]:
        """The entry moves in dependency order: an entry release that requires another entry's product comes after it;
        among those ready, the ones others need first (runtimes and frameworks before libraries), then by ecosystem and
        name as before. A cycle keeps the old order for what is left."""
        entry_of = {p: e for p, _, e in self.entries}
        needs = {p: {q for q in self.sub.requires.get(e, {}) if q in entry_of and q != p} for p, e in entry_of.items()}
        needed = {q for qs in needs.values() for q in qs}
        pending = sorted(self.entries, key=lambda e: (e[0] not in needed,
                                                       self.rel(e[2])["kind"] not in ("runtime", "framework"),
                                                       self._eco(e[0]), e[0]))
        out, done = [], set()
        while pending:
            e = next((x for x in pending if needs[x[0]] <= done), pending[0])
            out.append(e)
            done.add(e[0])
            pending.remove(e)
        return out

    def _needs_entry_before(self, prev: Step, s: Step) -> bool:
        """Does a release s moves to require a product prev moves in from outside the graph? Then s stays a deploy of
        its own after it: what it plugs into is in the graph first."""
        moved_in = {self.product(b) for a, b in prev.moves if self.sub.releases.get(a, {}).get("unknown")}
        return any(q in moved_in for _, b in s.moves for q in self.sub.requires.get(b, {}))

    def _merge(self, steps: list[Step], states: list[dict]) -> tuple[list[Step], list[dict]]:
        """Fewer deploys: adjacent plain steps (above) on the same track that touch different products become one.

        The merged deploy ends in the stack the second step ended in, which the plan checks anyway (the graph, and uv on
        the whole pin set), so merging adds no stack the plan didn't check; it only skips the one in between."""
        out: list[Step] = []
        out_states = [states[0]]
        last_plain = False
        for i, s in enumerate(steps):
            plain = self._plain(s, states[i], states[i + 1])
            same = (out[-1].track == s.track if plain is True else
                    {self._eco(self.product(b)) for _, b in out[-1].moves + s.moves}.__len__() == 1) if out else False
            if out and plain and last_plain == plain and same and len(out[-1].moves) + len(s.moves) <= MOVES_MAX and \
                    not ({self.product(b) for _, b in out[-1].moves} & {self.product(b) for _, b in s.moves}) and \
                    not self._needs_entry_before(out[-1], s):
                out[-1].moves = out[-1].moves + s.moves
                out[-1].n_primary = len(out[-1].moves)
                out[-1].unverified = out[-1].unverified + s.unverified
                out[-1].major = out[-1].major + s.major
                out_states[-1] = states[i + 1]
                continue
            s.n = len(out) + 1
            out.append(s)
            out_states.append(states[i + 1])
            last_plain = plain
        return out, out_states

    def _split_chain(self, start: dict[str, str], chain: list) -> list:
        """The faster searches can put many packages in one lockstep step (bluelog: Flask 1.1 -> 2.3 with SQLAlchemy
        1.3 -> 2.0 and seven more). For a step of SPLIT_MIN or more moves that crosses a breaking release, hold one of
        its breaking products on its newest line before that release and find a stack in between that keeps every edge
        (the same constraint solver as the end state); the step becomes two, each checked like any other."""
        out, state = [], dict(start)
        for action, moved, n_primary, new in chain:
            out.extend(self._split_step(state, action, moved, n_primary, new, 0))
            state = new
        return out

    def _split_step(self, before: dict, action: str, moved: list, n_primary: int, after: dict, depth: int) -> list:
        whole = [(action, moved, n_primary, after)]
        if len(moved) < SPLIT_MIN or depth > 3 or action not in ("upgrade", "lockstep"):
            return whole
        movers = [self.product(b) for _, b in moved]
        if any(a not in self.sub.releases or p in OS_PRODUCTS or self.provided.get(p) == "os"
               for (a, _), p in zip(moved, movers)):
            return whole
        primary = set(movers[:n_primary])
        best = None
        for h in [p for (a, b), p in zip(moved, movers) if self.breaks(a, b)]:
            rs = self.sub.by_product[h]
            hold = rs[rs.index(before[h]): rs.index(self.breaks(before[h], after[h])[0])][::-1]
            if not hold:
                continue
            domains = {h: hold}
            for p in movers:
                if p != h:
                    rp = self.sub.by_product[p]
                    domains[p] = rp[rp.index(before[p]): rp.index(after[p]) + 1][::-1]  # as far as the step goes first
            chosen = {p: r for p, r in after.items() if p not in movers}
            if not self._assign(list(chosen) + [h] + [p for p in movers if p != h], domains, chosen):
                continue
            mid = {**after, **{p: chosen[p] for p in movers}}
            n1 = sum(mid[p] != before[p] for p in movers)
            n2 = sum(mid[p] != after[p] for p in movers)
            if n1 == 0 or n2 == 0 or not all(self._fits(mid, p, mid[p]) for p in movers):
                continue
            key = (max(n1, n2), n2)
            if best is None or key < best[0]:
                best = (key, mid)
        if best is None:
            return whole
        mid = best[1]
        parts = []
        for frm, to in ((before, mid), (mid, after)):
            mv = [(frm[p], to[p]) for p in movers if frm[p] != to[p]]
            k = sum(self.product(b) in primary for _, b in mv) or 1
            mv = sorted(mv, key=lambda m: self.product(m[1]) not in primary)  # stable: primaries first
            parts += self._split_step(frm, action if k < len(mv) else "upgrade", mv, k, dict(to), depth + 1)
        return parts

    def _cap(self, steps: list[Step], states: list[dict]) -> tuple[list[Step], list[dict]]:
        """At most MOVES_MAX unrelated upgrades in one deploy (justdjango/django-react-ecommerce: step 1 bumped 13
        libraries). A plain step with more is cut into deploys of up to MOVES_MAX, in order, each move joining a deploy
        only if the stack after it keeps every edge; a lockstep keeps the size it needs."""
        out: list[Step] = []
        out_states = [states[0]]
        for i, s in enumerate(steps):
            if s.action != "upgrade" or s.n_primary < len(s.moves) or len(s.moves) <= MOVES_MAX:
                s.n = len(out) + 1
                out.append(s)
                out_states.append(states[i + 1])
                continue
            cur, rest = dict(states[i]), list(s.moves)
            while rest:
                chunk: list = []
                for m in rest:
                    if len(chunk) >= MOVES_MAX:
                        break
                    trial = {**cur, **{self.product(b): b for _, b in chunk + [m]}}
                    if all(self._fits(trial, self.product(b), b) for _, b in chunk + [m]):
                        chunk.append(m)
                chunk = chunk or list(rest)  # nothing fits alone: the rest stays one deploy
                for m in chunk:
                    cur[self.product(m[1])] = m[1]
                    rest.remove(m)
                moved = {self.product(b) for _, b in chunk}
                out.append(Step(len(out) + 1, "upgrade", chunk, track=s.track, n_primary=len(chunk),
                                unverified=[p for p in s.unverified if p in moved]))
                out_states.append(dict(cur))
        return out, out_states

    def _track_label(self, track: set[str]) -> str:
        if self.os_product in track or "python" in track:
            return "server"
        if "nodejs" in track:
            return "frontend build"
        return ", ".join(sorted(track))

    # ------------------------------------------------------------------ explanations

    def title(self, name: str) -> str:
        r = self.rel(name)
        return f"{r['title']} {r['cycle']}"

    def _start_title(self, name: str, start: dict) -> str:
        """The version the project pins, for the release it starts from, where the graph's node for it is part of a
        release line named by a later patch: tko22's psycopg2==2.7.5 is in the graph's "2.7.7" node (2.7.5 to 2.7.7),
        and "psycopg2 2.7.7 → 2.9.9" reads as a version the project never pinned."""
        from .api import pinned_version
        r = self.rel(name)
        v = pinned_version(self.stack, r["product"], r["cycle"]) if start.get(r["product"]) == name else None
        return f"{r['title']} {v}" if v else self.title(name)

    def exact(self, name: str) -> str:
        """Title with the patch release the registry evidence was read from (libraries and tools)."""
        r = self.rel(name)
        if r["kind"] in ("library", "tool", "framework") and r.get("latest") and r["latest"] != r["cycle"]:
            return f"{r['title']} {r['latest']}"
        return self.title(name)

    def eol_text(self, name: str, eol: dt.date) -> str:
        if eol <= self.today:
            return f"{self.title(name)} is past end of life ({eol.isoformat()})."
        return f"{self.title(name)} reaches end of life on {eol.isoformat()}, before your goal date {self.until.isoformat()}."

    def _edge_text(self, a: str, b: str) -> tuple[str, str]:
        c = self.sub.compat.get((a, b))
        if c:
            return c["evidence"], c["source"]
        if (a, b) in self.sub.undeclared and (a, b) not in self.observed:
            return "undeclared", self.sub.undeclared[(a, b)].get("source") or ""
        if (a, b) in self.observed:
            return "runs today", "your current stack"
        return "not checked", ""  # a release outside the graph: no edge either way

    def _safe_line(self, a: str, b: str) -> str | None:
        """A pair the step's state has, as its edge says; None for a pair no edge covers (one release outside the graph,
        the pair new in this step): never "declared" or "runs today" (pythonindia/junction printed "declared: Django
        REST framework 3.11.2 supports Django 1.9 (runs today)", which its requirements rule out)."""
        ev, _src = self._edge_text(a, b)
        if ev == "undeclared":
            return f"{self.exact(a)} with {self.title(b)}: not declared, but allowed by its requirements (test it)."
        if ev == "not checked":
            return None
        return f"{self.exact(a)} supports {self.title(b)} ({ev})."

    def _outside_pair(self, a: str, b: str) -> tuple[str, bool]:
        """A new pair with a release outside the graph, judged by the graph's requirement of a on b's product: its
        requires_dist specifier, or the versions its classifiers list. (text, ruled out)."""
        out = b if self.sub.releases.get(b, {}).get("unknown") else a
        req = self.sub.requires.get(a, {}).get(self.product(b))
        said = f"{self.exact(a)} with {self.title(b)}"
        if not req or self.sub.releases.get(a, {}).get("unknown"):
            return f"{said}: not checked ({self.title(out)} is outside the graph, and nothing either way is known).", False
        v, spec = self.rel(b)["cycle"], req["spec"]
        m = re.search(r"\(([<>=!~][^)]*)\)", spec) if req.get("evidence") == "requires_dist" else None
        allowed = None
        if m:
            from packaging.specifiers import InvalidSpecifier, SpecifierSet
            try:
                allowed = SpecifierSet(m.group(1)).contains(v, prereleases=True)
            except (InvalidSpecifier, InvalidVersion):
                allowed = None
        else:
            body = re.split(r" \(", spec, 1)[0]
            listed = re.findall(r"\d+(?:\.\d+)*", body)
            span = re.search(r"(\d+(?:\.\d+)*)–(\d+(?:\.\d+)*)", body)
            try:
                if span:
                    allowed = _v(span.group(1)) <= _v(v) <= _v(span.group(2))
                elif listed and "higher" not in body and ">" not in body:
                    allowed = v in listed
            except InvalidVersion:
                allowed = None
        if allowed is False:
            return (f"Test this step: {said}: {self.exact(a)} declares {spec} ({req['evidence']}), which rules out "
                    f"{self.title(b)}, outside the graph.", True)
        if allowed:
            return (f"{said}: {self.exact(a)} declares {spec} ({req['evidence']}); {self.title(out)} is outside the graph, "
                    "so no edge checks the pair.", False)
        return f"{said}: not checked ({self.title(out)} is outside the graph; {self.exact(a)} declares {spec}).", False

    def _explain(self, plan: Plan, states: list[dict]) -> None:
        end = states[-1]
        for i, step in enumerate(plan.steps):
            before, after = states[i], states[i + 1]
            if step.action == "remove":
                continue  # its summary and why come with it (insert_removals)
            parts = []
            for a, b in step.moves:
                same = self.product(a) == self.product(b)
                was = self._start_title(a, states[0])
                parts.append(f"{was} → {self.rel(b)['cycle']}" if same else f"{was} → {self.title(b)}")
            verb = {"os-upgrade": "Upgrade the OS", "replace": "Replace", "upgrade": "Upgrade",
                    "lockstep": "Upgrade"}[step.action]
            k = step.n_primary
            step.summary = f"{verb}: " + ", ".join(parts[:k])
            if parts[k:]:
                step.summary += " — in lockstep with " + ", ".join(parts[k:])
            primary = step.moves[0]
            for a, b in (step.moves if step.unverified else []):
                first = self.sub.by_product[self.product(b)][0]
                fits = ("the oldest release in the graph that fits the rest of the stack only with pairs no release "
                        "declares (flagged TEST)" if self.product(b) in self.entry_relaxed
                        else "the oldest release in the graph that fits the rest of the stack")
                step.why.append(f"{self.title(a)} is older than the graph covers ({self.title(first)} and later), so what it "
                                f"requires can't be checked. This step moves it to {self.title(b)}, {fits}.")
                step.because.append({"release": b, "reason": f"{self.title(a)} is not in the graph; entry release",
                                     "source": ""})
            if step.unverified:
                step.why.append("UNVERIFIED: a move from a release outside the graph can't be checked; test this step by hand"
                                + (" (they share one deploy: nothing is known about any of them either way)."
                                   if len(step.moves) > 1 else "."))
            for idx, (a, b) in enumerate(step.moves if not step.unverified else []):
                p = self.product(a)
                if idx >= k:
                    eff = self.effective_eol(before, p) if p in before else self.rel(a)["eol"]
                    if eff and eff <= plan.until:
                        step.why.append(self.eol_text(a, eff))
                    reason = self._lockstep_reason(a, b, step.moves[:k])
                    step.why.append(reason)
                    step.because.append({"release": a, "reason": reason, "source": self._lockstep_source(a, step.moves[:k])})
                    continue
                eff = self.effective_eol(before, p) if p in before else self.rel(a)["eol"]
                if eff and eff <= plan.until:
                    step.why.append(self.eol_text(a, eff))
                    step.because.append({"release": a, "reason": f"end of life {eff.isoformat()}",
                                         "source": self.rel(a).get("eol_source") or ""})
                blocker = self._first_conflict_later(a, i, states)
                if blocker and blocker[1] in {nb for _, nb in step.moves}:
                    blocker = None  # the partner moves in this same deploy: the lockstep line says it
                if blocker:
                    j, other, req = blocker
                    who, whom = (a, other) if req.get("a") == a else (other, a)
                    # a pair its requirements allow but its classifiers never named (certifi 2017 and Python 3.7, which
                    # didn't exist yet) is undeclared, not unsupported: moving first keeps the step declared
                    verb = "does not declare" if (who, whom) in self.sub.undeclared else "does not support"
                    step.why.append(
                        f"Must happen before step {j + 1}: {self.exact(who)} {verb} {self.title(whom)} "
                        f"(declares {req['spec']}; evidence: {req['evidence']})."
                    )
                    step.because.append({"release": other, "reason": f"{self.title(who)} {verb} {self.title(whom)}",
                                         "source": req.get("source") or ""})
                if p in plan.targets and b == end.get(p):
                    step.why.append(ASKED.format(title=self.rel(b)['title'], v=plan.targets[p]))
                why_not = self._why_not_next(p, b, after) or self._why_not_end(p, b, i, states, end)
                if why_not:
                    step.why.append(why_not[0])
                    step.because.append(why_not[1])
                if step.action == "replace" and idx == 0:
                    rep = self.sub.replaced[p]
                    step.why.append(rep["note"])
                    step.because.append({"release": a, "reason": "deprecated, replaced", "source": rep["source"]})
                if (p in OS_PRODUCTS or self.stepwise(p)) and b != end.get(p) and idx == 0:
                    title = self.rel(b)["title"]
                    if p in OS_PRODUCTS:
                        unit = "release" if p == "debian" else "LTS"
                        step.why.append(f"{title} upgrades go one {unit} at a time, so {self.title(b)} is a stepping stone.")
                    else:
                        step.why.append(f"{title}'s docs recommend upgrading one feature release at a time, "
                                        f"so {self.title(b)} is a stepping stone.")
                    step.because.append({"release": b, "reason": "stepping stone on the documented upgrade path",
                                         "source": (self.sub.paths.get(p) or {}).get("source") or ""})
            # Breaking releases crossed: declared compatible, but the API changes
            for a, b in step.moves:
                for r in self.breaks(a, b):
                    rr = self.rel(r)
                    step.breaking.append({"release": r, "note": rr["breaking"], "source": rr["breaking_source"]})
                    step.why.append(f"Breaking release: {rr['breaking']}. The packages declare it compatible, but your code "
                                    "may have to change; test this step.")
                    step.because.append({"release": r, "reason": f"breaking release: {rr['breaking']}",
                                         "source": rr["breaking_source"]})
            # New major versions with no migration notes in the graph: semver says the API may change
            for a, b in step.moves:
                majors = self.majors_crossed(a, b)
                if majors:
                    step.major.append({"release": b, "from": a, "majors": majors})
                    which = (f"is a new major version" if len(majors) == 1 and self.rel(b)["cycle"].split(".")[0] == str(majors[0])
                             else f"crosses major version{'s' if len(majors) > 1 else ''} {', '.join(map(str, majors))}")
                    # the same move crosses a breaking release with notes (OpenSlides' Pillow step: 8 and 9 have none,
                    # 10 has): say which majors the notes cover, not "no migration notes" beside them
                    noted = sorted({int(re.match(r"\d+", self.rel(r)["cycle"]).group(0)) for r in self.breaks(a, b)})
                    notes = (f"the graph's migration notes cover only {', '.join(map(str, noted))} (the breaking "
                             f"release{'s' if len(noted) > 1 else ''} above)" if noted
                             else "the graph has no migration notes for it")
                    step.why.append(f"Major version: {self.title(a)} → {self.title(b)} {which}, and {notes}: read the "
                                    "changelog and test this step.")
            # Partners of a component left outside the graph: how they run with it isn't checked
            moved_products = {self.product(b) for _, b in step.moves}
            for p, cycle in sorted(self.excluded.items()):
                touched = sorted(moved_products & self.partners.get(p, set()))
                if touched:
                    title = self.rel(self.sub.by_product[p][0])["title"]
                    step.unchecked.append(p)
                    step.why.append(f"UNVERIFIED: {title} {cycle} is outside the graph, so how it runs with the new "
                                    f"{', '.join(self.rel(self.sub.by_product[q][0])['title'] for q in touched)} isn't "
                                    "checked; test this step.")
            # Declared compatible now: every constraint touching a moved release holds in the new state
            for _, b in step.moves:
                pb = self.product(b)
                for x, y in [(b, after[q]) for q in self.sub.requires.get(b, {}) if after.get(q)] + \
                            [(c, b) for q, c in after.items() if q != pb and self.sub.requires.get(c, {}).get(pb)]:
                    line = self._safe_line(x, y)
                    if line is not None:
                        step.safe.append(line)
                        continue
                    text, ruled_out = self._outside_pair(x, y)
                    step.why.append(text)
                    if ruled_out:
                        step.outside_conflicts.append((x, y))
                if step.action == "os-upgrade" and pb in OS_PRODUCTS:
                    for q, rel in after.items():
                        if self.provided.get(q) == "os" and q not in OS_PRODUCTS:
                            info = self.sub.ship_info.get((b, rel))
                            if info:
                                step.safe.append(f"{self.title(b)} ships {self.title(rel)} ({info['package']}).")
            for a, b in sorted(self.undeclared_pairs(after) - self.undeclared_pairs(before)):
                u = self.sub.undeclared[(a, b)]
                step.untested.append((a, b))
                if (a, b) in self.tolerated:
                    nxt = next(r for r in self.sub.by_product[self.product(a)] if (r, b) in self.sub.compat
                               and self.sub.by_product[self.product(a)].index(r) > self.sub.by_product[self.product(a)].index(a))
                    step.why.append(f"Test this step: {self.exact(a)} declares {u['declared']} by its classifiers only, not "
                                    f"{self.title(b)}; it sets no requires_python, so pip installs it there. Every release that "
                                    f"declares {self.title(b)} is past a breaking release ({self.title(self.breaks(a, nxt)[0])}), "
                                    "so the plan keeps it rather than make that change for a classifier.")
                else:
                    step.why.append(f"Test this step: {self.exact(a)} does not declare {self.title(b)} (it declares {u['declared']}), "
                                    f"but its requirements allow it. No declared plan reaches the goal.")
                step.because.append({"release": b, "reason": f"{self.title(a)} does not declare {self.title(b)}; untested",
                                     "source": u.get("source") or ""})
            if not step.why:
                # The search keeps undeclared pairs to the ones the end state needs; say which one this move avoids
                for a, _ in step.moves:
                    blocker = self._first_conflict_later(a, i, states, ok=self.declared_ok)
                    if blocker:
                        j, other, req = blocker
                        who, whom = (a, other) if req.get("a") == a else (other, a)
                        step.why.append(
                            f"Must happen before step {j + 1}: {self.exact(who)} does not declare {self.title(whom)} "
                            f"(declares {req['spec']}; evidence: {req['evidence']}). Its requirements allow that pair, but the "
                            "plan avoids undeclared pairs where it can.")
                        step.because.append({"release": other, "reason": f"{self.title(who)} does not declare "
                                             f"{self.title(whom)}", "source": req.get("source") or ""})
                        break
            if not step.why:
                step.why.append("Keeps the later steps compatible.")
            step.why = list(dict.fromkeys(step.why))
            step.safe = list(dict.fromkeys(step.safe))

    def _why_not_next(self, p: str, b: str, after: dict[str, str]):
        """For a library that stops short of its newest release: what rules out the next one, right now?"""
        if self.rel(b)["kind"] not in ("library", "tool"):
            return None
        rs = self.sub.by_product.get(p, [])
        if b not in rs or rs.index(b) + 1 >= len(rs):
            return None
        c = rs[rs.index(b) + 1]
        for q, other in after.items():
            if q == p:
                continue
            req = self.sub.requires.get(c, {}).get(q)
            if req and not self.pair_ok(c, other):
                text = (f"Why not {self.exact(c)}: it does not support {self.title(other)}, which the stack runs at this step "
                        f"(it declares {req['spec']}; evidence: {req['evidence']}).")
                return text, {"release": c, "reason": f"{self.title(c)} does not support {self.title(other)}",
                              "source": req.get("source") or ""}
            req = self.sub.requires.get(other, {}).get(p)
            if req and not self.pair_ok(other, c):
                text = (f"Why not {self.exact(c)}: {self.exact(other)}, which the stack runs at this step, does not support it "
                        f"(it declares {req['spec']}; evidence: {req['evidence']}).")
                return text, {"release": c, "reason": f"{self.title(other)} does not support {self.title(c)}",
                              "source": req.get("source") or ""}
        if self.rel(c).get("breaking"):
            rc = self.rel(c)
            return (f"Why not {self.exact(c)}: it is a breaking release ({rc['breaking']}), and the goal doesn't need it.",
                    {"release": c, "reason": f"breaking release: {rc['breaking']}", "source": rc["breaking_source"]})
        return None

    def _why_not_end(self, p: str, b: str, i: int, states: list[dict], end: dict):
        """For a database that moves short of its end release (bakerydemo-2021: PostgreSQL 9.6 -> 10, then 11, then 16):
        the first step from this one on whose stack doesn't declare the end release, had the database jumped to it now.
        Django's docs name the PostgreSQL versions each Django release supports, so the database moves up with Django."""
        e = end.get(p)
        comp = self.stack.components.get(p)
        if self.rel(b).get("kind") != "database" or not e or e == b or (comp and comp.provided_by == "os"):
            return None  # a database the OS ships moves with the OS
        for j in range(i, len(states) - 1):
            for other in states[j + 1].values():
                req = self.sub.requires.get(other, {}).get(p)
                if not req or self.declared_ok(other, e):
                    continue
                u = self.sub.undeclared.get((other, e))
                said = u["declared"] if u else req["spec"]
                fw, db = self.rel(other)["title"], self.rel(e)["title"]
                text = (f"Why not {self.title(e)} now: {self.exact(other)}, which the stack runs at step {j + 1}, "
                        f"doesn't declare it ({said}; evidence: {req['evidence']})."
                        + (f" Each {fw} release's docs name the {db} versions it supports, so the database moves up with "
                           f"{fw} instead of jumping to {self.title(e)} under {fw} releases that never declared it."
                           if req["evidence"] == "django-docs" else ""))
                return text, {"release": other, "reason": f"{self.title(other)} does not declare {self.title(e)}",
                              "source": (u or req).get("source") or ""}
        return None

    def _lockstep_source(self, a: str, primaries: list[tuple[str, str]]) -> str:
        for a0, b0 in primaries:
            req = self.sub.requires.get(a, {}).get(self.product(b0)) or self.sub.requires.get(b0, {}).get(self.product(a))
            if req and req.get("source"):
                return req["source"]
        return ""

    def _lockstep_reason(self, a: str, b: str, primaries: list[tuple[str, str]]) -> str:
        """Why `a -> b` had to ride along with the step's primary moves."""
        bits = []
        for a0, b0 in primaries:
            req = self.sub.requires.get(a, {}).get(self.product(b0))
            if req and not self.pair_ok(a, b0):
                bits.append(f"{self.exact(a)} does not support {self.title(b0)} (declares {req['spec']}; {req['evidence']})")
            req = self.sub.requires.get(b0, {}).get(self.product(a))
            if req and not self.pair_ok(b0, a):
                bits.append(f"{self.exact(b0)} does not support {self.title(a)} (declares {req['spec']}; {req['evidence']})")
            req = self.sub.requires.get(b, {}).get(self.product(a0))
            if req and not self.pair_ok(b, a0) and self.product(a0) not in OS_PRODUCTS:
                bits.append(f"{self.exact(b)} does not support {self.title(a0)} (declares {req['spec']}; {req['evidence']})")
        if not bits:
            bits.append(f"{self.title(a)} cannot run next to the new releases")
        return "Lockstep: " + "; ".join(dict.fromkeys(bits)) + " — so both change in one deploy."

    def _first_conflict_later(self, a: str, i: int, states: list[dict], ok=None):
        """If release `a` had stayed, which later step would have broken an edge (ok, default pair_ok)?

        states[k] is the stack after k steps; step j (0-based) turns states[j] into states[j+1].
        Returns (j, other release, requirement row) for the first such later step.
        """
        ok = ok or self.pair_ok
        p = self.product(a)
        for j in range(i + 1, len(states) - 1):
            st = dict(states[j + 1])
            if p not in st:
                continue
            st[p] = a
            for q, req in self.sub.requires.get(a, {}).items():
                other = st.get(q)
                if other and not ok(a, other):
                    return j, other, req
            for q, other in st.items():
                req = self.sub.requires.get(other, {}).get(p)
                if req and not ok(other, a):
                    return j, other, req
        return None

    def _diagnose(self, start: dict[str, str], track: set[str]) -> list[str]:
        out = []
        for p in self.unmet(start, track):
            rs = self.sub.by_product.get(p, [])
            ok = [r for r in rs if (self.rel(r)["eol"] is None or self.rel(r)["eol"] > self.until)]
            if not ok:
                out.append(f"No release of {p} is supported on {self.until.isoformat()}.")
        # a package with no release for a line the goal needs (Flask-Script and Flask 2): name it, it is the blocker
        for p in sorted(track):
            a = start.get(p)
            for q, req in sorted(self.sub.requires.get(a, {}).items()) if a else []:
                if "has no release for" in (req.get("spec") or ""):
                    self.blockers.append((a, q, req["spec"]))
                    out.append(f"{self.title(a)} can't move past {req['spec'].split(' (')[0]}: {req['spec'].split(' (', 1)[1].rstrip(')')}. "
                               f"Replace or remove {self.rel(a)['title']} first, then plan again.")
        if not out:
            out.append(f"No order of upgrades found for {', '.join(sorted(track))}. "
                       "Try a later --until date, or install the runtime yourself (provided_by: self).")
        return out


def make_plan(conn, stack: Stack, until: dt.date, targets: dict[str, str] | None = None,
              step_releases: bool = True, seconds: float = PLAN_SECONDS) -> Plan:
    products = list(stack.components) + list(getattr(stack, "unknown", {}))
    sub = Subgraph.load(conn, products)
    return Planner(sub, stack, until, targets, step_releases=step_releases).search(seconds=seconds)
