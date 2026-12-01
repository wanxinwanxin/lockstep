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
lockstep move costs 1.5, so lockstep moves appear only when no safe order of
single moves exists. Afterwards every step is explained with the graph edges
that force its position in the order.
"""
from __future__ import annotations

import datetime as dt
import heapq
import itertools
from dataclasses import dataclass, field

from packaging.version import InvalidVersion, Version

from . import graph as G
from .stack import OS_PRODUCTS, Stack

# Products whose upgrades must not skip a long-term-support release.
HOP_SOURCES = {
    "ubuntu": "https://ubuntu.com/server/docs/how-to-upgrade-your-release",
    "debian": "https://www.debian.org/releases/stable/release-notes/ch-upgrading.en.html",
    "django": "https://docs.djangoproject.com/en/stable/howto/upgrade-version/",
}
LTS_HOP_PRODUCTS = {"django"}
LOCKSTEP_COST = 1.5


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
        return cls(releases, by_product, compat, requires, ships, ship_info, next_of, replaced)


@dataclass
class Step:
    n: int
    action: str                      # "upgrade" | "os-upgrade" | "replace" | "lockstep"
    moves: list[tuple[str, str]]     # (from release, to release)
    track: str = ""
    n_primary: int = 1               # moves[n_primary:] ride along in lockstep
    summary: str = ""
    why: list[str] = field(default_factory=list)
    safe: list[str] = field(default_factory=list)
    because: list[dict] = field(default_factory=list)  # {release, reason, source}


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


class Planner:
    def __init__(self, sub: Subgraph, stack: Stack, until: dt.date, targets: dict[str, str] | None = None):
        self.sub = sub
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
        # When no release of a product is supported until the goal date, aim for its longest-supported one
        self.best_eol: dict[str, dt.date] = {}
        self.notes: list[str] = []
        for p in sorted(self.start):
            eols = [self.sub.releases[r]["eol"] for r in sub.by_product.get(p, [])]
            if eols and all(e is not None and e <= until for e in eols):
                best = max(eols)
                self.best_eol[p] = best
                rel = next(r for r in sub.by_product[p] if self.sub.releases[r]["eol"] == best)
                self.notes.append(f"No {self.sub.releases[rel]['title']} release is supported until {until.isoformat()} yet; "
                                  f"aiming for {self.sub.releases[rel]['title']} {self.sub.releases[rel]['cycle']}, supported until {best.isoformat()}.")

    # ------------------------------------------------------------------ rules

    def rel(self, name: str) -> dict:
        return self.sub.releases[name]

    def product(self, name: str) -> str:
        return self.sub.releases[name]["product"]

    def pair_ok(self, a: str, b: str) -> bool:
        return (a, b) in self.sub.compat or (a, b) in self.observed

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

    def effective_eol(self, state: dict[str, str], p: str) -> dt.date | None:
        eol = self.rel(state[p])["eol"]
        if eol is None:
            return None
        if self.provided.get(p) == "os" and self.os_product in state and p not in OS_PRODUCTS:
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

    def heuristic(self, state: dict[str, str], products: set[str]) -> int:
        unmet = self.unmet(state, products)
        os_group = [p for p in unmet if p in OS_PRODUCTS or self.provided.get(p) == "os"]
        return len([p for p in unmet if p not in os_group]) + (1 if os_group else 0)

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
        return groups

    # ------------------------------------------------------------------ moves

    def _later(self, p: str, a: str) -> list[str]:
        rs = self.sub.by_product.get(p, [])
        if a not in rs:
            return []
        later = rs[rs.index(a) + 1:]
        if p in LTS_HOP_PRODUCTS:
            out = []
            for b in later:
                out.append(b)
                if self.rel(b).get("lts"):
                    break
            return out
        return later

    def _fits(self, state: dict[str, str], p: str, b: str) -> bool:
        trial = dict(state)
        trial[p] = b
        return not self.broken_edges(trial, {p})

    def _candidates(self, state: dict[str, str], p: str, a: str) -> list[str]:
        """A few useful targets for bumping p: the newest release that fits now, and the newest overall."""
        later = self._later(p, a)
        if not later:
            return []
        if p in LTS_HOP_PRODUCTS:
            return later  # few, and each LTS matters
        picks = []
        fitting = [b for b in later if self._fits(state, p, b)]
        if fitting:
            picks.append(fitting[-1])
            if fitting[0] not in picks:
                picks.append(fitting[0])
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
        """Bump components that break edges with the fixed ones to the newest release that fits.

        Returns (new state, extra moves) or None when no single bump can repair an edge.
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
                    if p not in fixed and p in track and p not in OS_PRODUCTS and self.provided.get(p) != "os":
                        culprits.append(p)
            if not culprits:
                return None
            p = culprits[0]
            cur = state[p]
            options = [b for b in self._later(p, cur) if self._fits(state, p, b)]
            if not options:
                return None
            state[p] = options[-1]
            extra.append((cur, options[-1]))
            fixed = fixed | {p}
        return None

    def moves(self, state: dict[str, str], track: set[str]):
        for p in sorted(track):
            a = state.get(p)
            if a is None:
                continue
            if p in OS_PRODUCTS:
                nxt = self.sub.next_of.get(a)
                if not nxt:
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
                yield from self._finish("os-upgrade", moved, new, inherent, track)
                continue
            if self.provided.get(p) == "os":
                continue  # moves only with its OS
            for b in self._candidates(state, p, a):
                new = dict(state)
                new[p] = b
                yield from self._finish("upgrade", [(a, b)], new, {p}, track)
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
                    yield from self._finish("replace", [(a, b)], new, {q}, track | {q})

    def _finish(self, action, moved, new, fixed, track):
        if not self.ships_ok(new, track):
            return
        if not self.broken_edges(new, fixed):
            yield action, moved, new, 1.0, len(moved)
            return
        repaired = self._repair(new, fixed, track)
        if repaired is None:
            return
        state, extra = repaired
        if self.broken_edges(state):
            return
        yield ("lockstep" if action == "upgrade" else action), moved + extra, state, 1.0 + LOCKSTEP_COST * len(extra), len(moved)

    # ------------------------------------------------------------------ search

    def _search_track(self, start: dict[str, str], track: set[str], max_states: int):
        key = lambda s: tuple(sorted(s.items()))
        counter = itertools.count()
        k0 = key(start)
        open_heap = [(self.heuristic(start, track), self.staleness(start), next(counter), 0.0, k0)]
        came_from: dict[tuple, tuple | None] = {k0: None}
        g_cost = {k0: 0.0}
        explored = 0
        while open_heap:
            f, stale, _, g, k = heapq.heappop(open_heap)
            if g > g_cost.get(k, float("inf")):
                continue
            state = dict(k)
            explored += 1
            if not self.unmet(state, track):
                chain = []
                while came_from[k] is not None:
                    prev, action, moved, n_primary = came_from[k]
                    chain.append((action, moved, n_primary, dict(k)))
                    k = prev
                chain.reverse()
                return chain, explored
            if explored > max_states:
                break
            for action, moved, new, cost, n_primary in self.moves(state, track):
                nk = key(new)
                ng = g + cost
                if ng < g_cost.get(nk, float("inf")):
                    g_cost[nk] = ng
                    came_from[nk] = (k, action, moved, n_primary)
                    heapq.heappush(open_heap, (ng + self.heuristic(new, track), self.staleness(new), next(counter), ng, nk))
        return None, explored

    def search(self, max_states: int = 50_000) -> Plan:
        state = dict(self.start)
        states = [dict(state)]
        steps: list[Step] = []
        explored = 0
        problems = []
        for track in self.tracks():
            if not self.unmet(state, track):
                continue
            chain, n = self._search_track(state, track, max_states)
            explored += n
            if chain is None:
                problems.extend(self._diagnose(state, track))
                continue
            label = self._track_label(track)
            for action, moved, n_primary, new in chain:
                steps.append(Step(len(steps) + 1, action, moved, track=label, n_primary=n_primary))
                state = new
                states.append(dict(state))
        plan = Plan(self.stack.name, self.until, self.targets, dict(self.start),
                    state if not problems else None, steps, problems, explored, notes=list(self.notes))
        self._explain(plan, states)
        return plan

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
        return "runs today", "your current stack"

    def _explain(self, plan: Plan, states: list[dict]) -> None:
        end = states[-1]
        for i, step in enumerate(plan.steps):
            before, after = states[i], states[i + 1]
            parts = []
            for a, b in step.moves:
                same = self.product(a) == self.product(b)
                parts.append(f"{self.title(a)} → {self.rel(b)['cycle']}" if same else f"{self.title(a)} → {self.title(b)}")
            verb = {"os-upgrade": "Upgrade the OS", "replace": "Replace", "upgrade": "Upgrade",
                    "lockstep": "Upgrade"}[step.action]
            k = step.n_primary
            step.summary = f"{verb}: " + ", ".join(parts[:k])
            if parts[k:]:
                step.summary += " — in lockstep with " + ", ".join(parts[k:])
            primary = step.moves[0]
            for idx, (a, b) in enumerate(step.moves):
                p = self.product(a)
                if idx >= k:
                    eff = self.effective_eol(before, p) if p in before else self.rel(a)["eol"]
                    if eff and eff <= plan.until:
                        step.why.append(self.eol_text(a, eff))
                    reason = self._lockstep_reason(a, b, step.moves[:k])
                    step.why.append(reason)
                    step.because.append({"release": a, "reason": reason, "source": ""})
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
                    step.why.append(
                        f"Must happen before step {j + 1}: {self.exact(who)} does not support {self.title(whom)} "
                        f"(declares {req['spec']}; evidence: {req['evidence']})."
                    )
                    step.because.append({"release": other, "reason": f"{self.title(who)} does not support {self.title(whom)}",
                                         "source": req.get("source") or ""})
                if p in plan.targets and b == end.get(p):
                    step.why.append(f"You asked for {self.rel(b)['title']} {plan.targets[p]} or later.")
                if step.action == "replace" and idx == 0:
                    rep = self.sub.replaced[p]
                    step.why.append(rep["note"])
                    step.because.append({"release": a, "reason": "deprecated, replaced", "source": rep["source"]})
                if p in HOP_SOURCES and b != end.get(p) and idx == 0:
                    unit = "release" if p == "debian" else "LTS"
                    step.why.append(f"{self.rel(b)['title']} upgrades go one {unit} at a time, so {self.title(b)} is a stepping stone.")
            # Safe now: every constraint touching a moved release holds in the new state
            for _, b in step.moves:
                pb = self.product(b)
                for q, req in self.sub.requires.get(b, {}).items():
                    other = after.get(q)
                    if other:
                        ev, _src = self._edge_text(b, other)
                        step.safe.append(f"{self.exact(b)} supports {self.title(other)} ({ev}).")
                for q, c in after.items():
                    if q == pb:
                        continue
                    if self.sub.requires.get(c, {}).get(pb):
                        ev, _src = self._edge_text(c, b)
                        step.safe.append(f"{self.exact(c)} supports {self.title(b)} ({ev}).")
                if step.action == "os-upgrade" and pb in OS_PRODUCTS:
                    for q, rel in after.items():
                        if self.provided.get(q) == "os" and q not in OS_PRODUCTS:
                            info = self.sub.ship_info.get((b, rel))
                            if info:
                                step.safe.append(f"{self.title(b)} ships {self.title(rel)} ({info['package']}).")
            if not step.why:
                step.why.append("Keeps the later steps compatible.")
            step.why = list(dict.fromkeys(step.why))
            step.safe = list(dict.fromkeys(step.safe))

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

    def _first_conflict_later(self, a: str, i: int, states: list[dict]):
        """If release `a` had stayed, which later step would have broken an edge?

        states[k] is the stack after k steps; step j (0-based) turns states[j] into states[j+1].
        Returns (j, other release, requirement row) for the first such later step.
        """
        p = self.product(a)
        for j in range(i + 1, len(states) - 1):
            st = dict(states[j + 1])
            if p not in st:
                continue
            st[p] = a
            for q, req in self.sub.requires.get(a, {}).items():
                other = st.get(q)
                if other and not self.pair_ok(a, other):
                    return j, other, req
            for q, other in st.items():
                req = self.sub.requires.get(other, {}).get(p)
                if req and not self.pair_ok(other, a):
                    return j, other, req
        return None

    def _diagnose(self, start: dict[str, str], track: set[str]) -> list[str]:
        out = []
        for p in self.unmet(start, track):
            rs = self.sub.by_product.get(p, [])
            ok = [r for r in rs if (self.rel(r)["eol"] is None or self.rel(r)["eol"] > self.until)]
            if not ok:
                out.append(f"No release of {p} is supported on {self.until.isoformat()}.")
        if not out:
            out.append(f"No safe order found for {', '.join(sorted(track))}. "
                       "Try a later --until date, or install the runtime yourself (provided_by: self).")
        return out


def make_plan(conn, stack: Stack, until: dt.date, targets: dict[str, str] | None = None) -> Plan:
    products = list(stack.components)
    sub = Subgraph.load(conn, products)
    return Planner(sub, stack, until, targets).search()
