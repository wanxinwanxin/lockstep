"""Open the Lockstep store and run the Cypher behind every command."""
from __future__ import annotations

import datetime as dt
import os
from contextlib import contextmanager
from pathlib import Path

import relate

from .catalog import STORE_DIR


@contextmanager
def open_store(store: Path | str = STORE_DIR, read_only: bool = False):
    os.environ.setdefault("RELATE_SNAPSHOT_FORMAT", "markdown")
    conn = relate.connect(str(store), read_only=read_only)
    try:
        yield conn
    finally:
        conn.close()


def rows(conn, query: str, params: dict | None = None) -> list[dict]:
    return [dict(r) for r in conn.execute(query, params or {})]


def to_date(value) -> dt.date | None:
    if value is None:
        return None
    if isinstance(value, dt.date):
        return value
    if hasattr(value, "to_native"):
        return value.to_native()
    return dt.date.fromisoformat(str(value)[:10])


# --------------------------------------------------------------------------
# Stacks
# --------------------------------------------------------------------------

SAVE_STACK = """
MERGE (s:Stack {name: $name})
SET s.description = $description, s.source = $source, s.unknown = $unknown, s.pins = $pins, s.dev = $dev, s.lock_only = $lock_only,
    s.npm_locked = $npm_locked, s.settings = $settings,
    // what the scan assumed (a Python the repo names nowhere): only where it did, so other stacks' files don't change
    s.assumed = CASE WHEN size($assumed) > 0 THEN $assumed ELSE null END
WITH s
OPTIONAL MATCH (s)-[old:USES]->()
DELETE old
WITH DISTINCT s
UNWIND $components AS c
MATCH (r:Release {name: c.release})
CREATE (s)-[:USES {provided_by: c.provided_by}]->(r)
"""


def save_stack(conn, stack) -> None:
    conn.execute(SAVE_STACK, {
        "name": stack.name,
        "description": stack.description,
        "source": stack.source,
        "components": [
            {"release": f"{p}-{c.cycle}", "provided_by": c.provided_by}
            for p, c in stack.components.items()
        ],
        # versions outside the graph: "product=version=provided_by"
        "unknown": [f"{p}={c.cycle}={c.provided_by}" for p, c in sorted(getattr(stack, "unknown", {}).items())],
        # the project's PyPI requirements as written, for the resolver check (empty for a hand-written stack)
        "pins": sorted(getattr(stack, "pins", {}).values()),
        "dev": list(getattr(stack, "dev", []) or []),
        "lock_only": list(getattr(stack, "lock_only", []) or []),
        "npm_locked": list(getattr(stack, "npm_locked", []) or []),
        "settings": list(getattr(stack, "settings", []) or []),
        "assumed": list(getattr(stack, "assumed", []) or []) or [
            n for n in getattr(stack, "notes", []) if n.startswith("no Python version found") and "assumed Python" in n],
    })


# --------------------------------------------------------------------------
# Status: what is past end of life, counting who provides it
# --------------------------------------------------------------------------

STATUS = """
MATCH (s:Stack {name: $stack})-[u:USES]->(r:Release)-[:RELEASE_OF]->(p:Product)
OPTIONAL MATCH (s)-[:USES]->(os:Release)-[sh:SHIPS]->(r)
WHERE u.provided_by = 'os'
WITH p, r, u, os, sh,
     // universe is community-maintained: Ubuntu's support period doesn't extend what it ships there (Node.js)
     CASE WHEN os IS NOT NULL AND coalesce(sh.component, 'main') <> 'universe' AND (r.eol IS NULL OR os.eol > r.eol)
          THEN os.eol ELSE r.eol END AS effective_eol
RETURN p.name AS product, p.title AS title, p.kind AS kind, r.cycle AS cycle, r.latest AS latest,
       r.eol AS upstream_eol, CASE WHEN sh.component = 'universe' THEN null ELSE os.name END AS patched_by,
       sh.component AS component, effective_eol,
       effective_eol IS NOT NULL AND effective_eol <= date($on) AS past_eol,
       r.eol_source AS source
ORDER BY CASE p.kind WHEN 'os' THEN 0 WHEN 'runtime' THEN 1 WHEN 'database' THEN 2 WHEN 'framework' THEN 3 WHEN 'library' THEN 4 ELSE 5 END, p.name
"""

# Pairs inside the stack that the graph does not vouch for
CONFLICTS = """
MATCH (s:Stack {name: $stack})-[:USES]->(a:Release)-[req:REQUIRES]->(p:Product)<-[:RELEASE_OF]-(b:Release)<-[:USES]-(s)
WHERE NOT (a)-[:COMPATIBLE_WITH]->(b)
RETURN a.name AS release, b.name AS conflicts_with, req.spec AS requires, req.evidence AS evidence, req.source AS source
"""


# --------------------------------------------------------------------------
# Why: is a target release blocked by the stack, and what would unblock it?
# --------------------------------------------------------------------------

WHY = """
MATCH (t:Release {name: $target})-[req:REQUIRES]->(p:Product)
MATCH (s:Stack {name: $stack})-[u:USES]->(cur:Release)-[:RELEASE_OF]->(p)
OPTIONAL MATCH (t)-[ok:COMPATIBLE_WITH]->(cur)
OPTIONAL MATCH (t)-[:COMPATIBLE_WITH]->(alt:Release)-[:RELEASE_OF]->(p)
WITH t, req, p, u, cur, ok, alt ORDER BY alt.released
WITH t, req, p, u, cur, ok, collect(alt.cycle) AS works_with
RETURN p.name AS product, p.title AS title, cur.cycle AS current, u.provided_by AS provided_by,
       ok IS NOT NULL AS satisfied, req.spec AS requires, req.evidence AS evidence, req.source AS source,
       works_with
ORDER BY satisfied, product
"""

# For a blocked runtime or database the stack takes from its OS: which OS releases ship one that works?
WHY_OS = """
MATCH (t:Release {name: $target})-[:COMPATIBLE_WITH]->(alt:Release {product: $product})
MATCH (os:Release)-[sh:SHIPS]->(alt)
MATCH (s:Stack {name: $stack})-[:USES]->(cur_os:Release)
WHERE cur_os.product = os.product AND os.released >= cur_os.released
RETURN os.name AS os_release, os.product AS os_product, os.cycle AS os_cycle, alt.cycle AS ships,
       sh.package AS package, sh.source AS source, os.eol AS os_eol
ORDER BY os.released
"""

# If the stack takes the target's product from its OS: which OS releases ship the target?
SHIPPED_BY = """
MATCH (s:Stack {name: $stack})-[u:USES {provided_by: 'os'}]->(:Release)-[:RELEASE_OF]->(p:Product)<-[:RELEASE_OF]-(t:Release {name: $target})
MATCH (s)-[:USES]->(cur_os:Release)-[:SHIPS]->(:Release)-[:RELEASE_OF]->(p)
OPTIONAL MATCH (os:Release)-[sh:SHIPS]->(t)
WHERE os.product = cur_os.product
RETURN cur_os.name AS stack_os, os.name AS os_release, sh.package AS package, sh.source AS source,
       os = cur_os AS current_os
ORDER BY os.released
"""

# Which releases would a given move break? (the reverse view: who depends on this product)
DEPENDENTS = """
MATCH (s:Stack {name: $stack})-[:USES]->(a:Release)-[req:REQUIRES]->(:Product {name: $product})
OPTIONAL MATCH (a)-[ok:COMPATIBLE_WITH]->(:Release {name: $candidate})
RETURN a.name AS release, a.product AS product, a.cycle AS cycle, ok IS NOT NULL AS still_ok,
       req.spec AS requires, req.evidence AS evidence, req.source AS source
ORDER BY still_ok, release
"""


# Lockstep traps across the whole graph: for adjacent releases a -> b of a product, libraries that
# support a and support b, but never with the same release. Moving from a to b forces that library to
# change in the same deploy.
TRAPS = """
MATCH (a:Release)-[:NEXT]->(b:Release)
MATCH (p:Product {name: a.product})
MATCH (lib:Product)<-[:RELEASE_OF]-(:Release)-[:REQUIRES]->(p)
WITH DISTINCT a, b, lib
WHERE EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(a) }
  AND EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(b) }
  AND NOT EXISTS { MATCH (a)<-[:COMPATIBLE_WITH]-(r:Release)-[:COMPATIBLE_WITH]->(b) WHERE r.product = lib.name }
RETURN a.product AS product, a.cycle AS from, b.cycle AS to, lib.name AS library
ORDER BY product, from, library
"""


# --------------------------------------------------------------------------
# Planner input: the compatibility subgraph around a stack's products
# --------------------------------------------------------------------------

SUBGRAPH_RELEASES = """
MATCH (r:Release)-[:RELEASE_OF]->(p:Product)
WHERE p.name IN $products
RETURN r.name AS name, p.name AS product, p.title AS title, p.kind AS kind, r.cycle AS cycle,
       r.latest AS latest, r.released AS released, r.eol AS eol, r.lts AS lts, r.eol_source AS eol_source,
       r.breaking AS breaking, r.breaking_source AS breaking_source
"""

SUBGRAPH_COMPAT = """
MATCH (a:Release)-[c:COMPATIBLE_WITH]->(b:Release)
WHERE a.product IN $products AND b.product IN $products
RETURN a.name AS a, b.name AS b, c.evidence AS evidence, c.source AS source
"""

SUBGRAPH_REQUIRES = """
MATCH (a:Release)-[r:REQUIRES]->(p:Product)
WHERE a.product IN $products AND p.name IN $products
RETURN a.name AS a, p.name AS product, r.spec AS spec, r.evidence AS evidence, r.source AS source
"""

SUBGRAPH_SHIPS = """
MATCH (os:Release)-[s:SHIPS]->(x:Release)
WHERE os.product IN $products
RETURN os.name AS os, x.name AS release, x.product AS product, s.package AS package, s.source AS source,
       s.component AS component
"""

SUBGRAPH_NEXT = """
MATCH (a:Release)-[:NEXT]->(b:Release)
WHERE a.product IN $products
RETURN a.name AS a, b.name AS b
"""

SUBGRAPH_PRODUCTS = """
MATCH (p:Product) WHERE p.name IN $products
RETURN p.name AS name, p.title AS title, p.upgrade_path AS path, p.upgrade_source AS source
"""

SUBGRAPH_UNDECLARED = """
MATCH (a:Release)-[u:UNDECLARED]->(b:Release)
WHERE a.product IN $products AND b.product IN $products
RETURN a.name AS a, b.name AS b, u.declared AS declared, u.source AS source
"""

SUBGRAPH_REPLACED = """
MATCH (a:Product)-[r:REPLACED_BY]->(b:Product)
WHERE a.name IN $products
RETURN a.name AS product, b.name AS replacement, r.note AS note, r.source AS source
"""


# --------------------------------------------------------------------------
# Plans: persisted so an agent can execute them step by step
# --------------------------------------------------------------------------

SAVE_PLAN = """
MATCH (s:Stack {name: $stack})
OPTIONAL MATCH (s)<-[:FOR]-(old:Plan)-[:HAS_STEP]->(oldstep:Step)
DETACH DELETE oldstep
WITH DISTINCT s
OPTIONAL MATCH (s)<-[:FOR]-(oldplan:Plan)
DETACH DELETE oldplan
WITH DISTINCT s
CREATE (plan:Plan {name: $name, created: date($created), goal: $goal, until: date($until), steps: size($steps)})-[:FOR]->(s)
WITH plan
UNWIND $steps AS st
CREATE (plan)-[:HAS_STEP {n: st.n}]->(step:Step {name: $name + '-' + toString(st.n), n: st.n,
        action: st.action, summary: st.summary, why: st.why, status: 'todo', body: st.body,
        track: st.track, lockstep: st.lockstep, untested: st.untested, breaking: st.breaking,
        unverified: st.unverified, major: st.major, edits: st.edits, bumps: st.bumps, outside_test: st.outside_test,
        unchecked_pins: st.unchecked_pins, resolver: st.resolver, resolver_detail: st.resolver_detail})
WITH step, st
UNWIND st.moves AS mv
MATCH (t:Release {name: mv.to})
CREATE (step)-[:MOVES {from: mv.from, lockstep: mv.lockstep}]->(t)
"""

# FROM edges, for moves that start at a release in the graph (an UNVERIFIED entry step starts outside it)
LINK_STEP_FROM = """
UNWIND $froms AS x
MATCH (step:Step {name: x.step}), (f:Release {name: x.release})
CREATE (step)-[:FROM]->(f)
"""

LINK_STEP_REASONS = """
UNWIND $links AS l
MATCH (step:Step {name: l.step}), (r:Release {name: l.release})
CREATE (step)-[:BECAUSE {reason: l.reason, source: l.source}]->(r)
"""

LINK_STEP_ORDER = """
UNWIND $pairs AS pair
MATCH (a:Step {name: pair.a}), (b:Step {name: pair.b})
CREATE (a)-[:THEN]->(b)
"""

PLAN_STEPS = """
MATCH (:Stack {name: $stack})<-[:FOR]-(plan:Plan)-[:HAS_STEP]->(step:Step)
OPTIONAL MATCH (step)-[:FROM]->(f:Release)
OPTIONAL MATCH (step)-[:MOVES]->(t:Release)
WITH plan, step, collect(DISTINCT f.name) AS from_releases, collect(DISTINCT t.name) AS to_releases
RETURN plan.name AS plan, plan.goal AS goal, step.n AS n, step.action AS action, step.summary AS summary,
       step.why AS why, step.status AS status, step.track AS track, step.breaking AS breaking,
       step.unverified AS unverified, step.untested AS untested, step.lockstep AS lockstep, step.major AS major,
       step.edits AS edits, step.bumps AS bumps, step.outside_test AS outside_test, step.unchecked_pins AS unchecked_pins,
       step.resolver AS resolver, step.resolver_detail AS resolver_detail, from_releases, to_releases
ORDER BY n
"""

# The proof of one step, in Relate: every REQUIRES edge between two releases of the stack after the step, and what meets
# it. The same check the explorer runs live on each step ("10 of 10 requirement edges met"), and the test suite runs on
# every state of every plan. $state: the step's releases; $today: the stack's releases before the plan (pairs that
# already run together are tolerated by design).
PROVE_STEP = """
UNWIND $state AS name
MATCH (a:Release {name: name})-[req:REQUIRES]->(:Product)<-[:RELEASE_OF]-(b:Release)
WHERE b.name IN $state
OPTIONAL MATCH (a)-[c:COMPATIBLE_WITH]->(b)
OPTIONAL MATCH (a)-[u:UNDECLARED]->(b)
RETURN a.name AS release, b.name AS requires, req.spec AS spec,
       CASE WHEN c IS NOT NULL THEN 'met'
            WHEN a.name IN $today AND b.name IN $today THEN 'runs today'
            WHEN u IS NOT NULL THEN 'undeclared'
            ELSE 'unmet' END AS verdict,
       c.evidence AS evidence, c.source AS source
ORDER BY verdict DESC, release, requires
"""

# what a saved plan's steps move, read back from the graph (and the stack's releases, to rebuild the start)
PLAN_MOVES = """
MATCH (s:Stack {name: $stack})<-[:FOR]-(:Plan)-[:HAS_STEP]->(st:Step)-[m:MOVES]->(t:Release)
OPTIONAL MATCH (f:Release {name: m.from})
RETURN st.n AS n, st.status AS status, m.from AS from_release, f.product AS from_product, t.name AS to_release,
       t.product AS to_product
ORDER BY n
"""

STACK_RELEASES = """
MATCH (:Stack {name: $stack})-[:USES]->(r:Release)
RETURN r.product AS product, r.name AS release
"""

MARK_STEP = """
MATCH (:Stack {name: $stack})<-[:FOR]-(:Plan)-[:HAS_STEP]->(step:Step {n: $n})
SET step.status = $status, step.updated = date($today)
RETURN step.name AS step, step.summary AS summary, step.status AS status
"""

APPLY_STEP = """
MATCH (s:Stack {name: $stack})<-[:FOR]-(:Plan)-[:HAS_STEP]->(step:Step {n: $n})-[mv:MOVES]->(t:Release)
MATCH (s)-[u:USES]->(old:Release {name: mv.from})
CREATE (s)-[:USES {provided_by: u.provided_by}]->(t)
DELETE u
RETURN old.name AS old, t.name AS new
"""
