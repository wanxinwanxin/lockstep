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
