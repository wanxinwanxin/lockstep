# Cypher worth trying


```bash
.venv/bin/lockstep traps     # adjacent releases anywhere in the graph that force a library to move in the same deploy
```

`traps` runs one Cypher query over the whole graph. For adjacent releases `a → b` of any product, it finds libraries
that have releases supporting `a` and releases supporting `b`, but no single release supporting both, so crossing from
`a` to `b` forces that library to change in the same deploy. (An OS upgrade can jump a runtime over several releases at
once, like Node.js 12 → 18 on Ubuntu 24.04; the planner catches those per stack, as in `dashboard-2022`.)

```cypher
MATCH (a:Release)-[:NEXT]->(b:Release)
MATCH (p:Product {name: a.product})
MATCH (lib:Product)<-[:RELEASE_OF]-(:Release)-[:REQUIRES]->(p)
WITH DISTINCT a, b, lib
WHERE EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(a) }
  AND EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(b) }
  AND NOT EXISTS { MATCH (a)<-[:COMPATIBLE_WITH]-(r:Release)-[:COMPATIBLE_WITH]->(b) WHERE r.product = lib.name }
RETURN a.product AS product, a.cycle AS from, b.cycle AS to, lib.name AS library
```

With release lines split at patch level (see [How Lockstep plans](planner.md)), it finds one: Node.js 17 → 18 with node-sass. The opposite question,
which release *bridges* two releases, is a two-hop pattern:

```cypher
MATCH (:Release {name: 'django-3.2'})<-[:COMPATIBLE_WITH]-(r:Release {product: 'djangorestframework'})
      -[:COMPATIBLE_WITH]->(:Release {name: 'django-4.2'})
RETURN r.name, r.latest          // djangorestframework-3.15.1, the only bridge
```

The explorer's Cypher console has these and five more as one-click samples.

## Prove a plan

```bash
.venv/bin/lockstep prove priya-shop     # Relate checks every saved step of the plan, one query per step
```

The planner orders the steps in Python; this checks each saved step in the graph, without the planner. For each step,
the stack after it is rebuilt from the plan's `Step` nodes (the stack's releases, then each step's `MOVES`, a
replacement dropping the package it replaces, a "replace or remove" step dropping the package), and one query checks
every `REQUIRES` edge between two of its releases:

```cypher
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
```

`$state` is the step's releases, `$today` the stack's releases before the plan. A `met` edge has a `COMPATIBLE_WITH`
edge, with its evidence and source; a pair that already `runs today` is tolerated by design; an `undeclared` pair
holds only if the step that brings it is flagged TEST; anything else is `unmet`, and `lockstep prove` exits 1. On
priya-shop every step meets 10 of 10 edges (steps 1 and 2: 9 by `COMPATIBLE_WITH`, and DRF 3.12 with Django 3.2 already
runs today). CI runs it on the six example plans: 1,111 edges over 90 steps, none unmet. The explorer runs the same check on
the step you click ("10 of 10 requirement edges are met"); `lockstep prove <stack> --json`, or the MCP tool
`lockstep_prove`, returns each step's edges and the query itself.

