"""Export the store for the browser explorer (web/graph.json).

The browser runs Relate compiled to WebAssembly in memory, so it cannot open
the markdown vault directly. This dumps every node and relationship with its
properties; web/app.js loads them back with UNWIND ... CREATE and then runs
the same Cypher the CLI runs.

To keep the explorer's cold load short, it gets the core graph: every product except those the catalog marks
`explorer: false` (the long tail added for coverage), unless a saved stack or plan uses them. The CLI, MCP server and
scanner always use the whole store.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from . import api
from . import graph as G
from .catalog import product_index

LABELS = ["Product", "Release", "Stack", "Plan", "Step"]
REL_TYPES = ["RELEASE_OF", "NEXT", "SHIPS", "REQUIRES", "COMPATIBLE_WITH", "UNDECLARED", "REPLACED_BY", "USES",
             "FOR", "HAS_STEP", "FROM", "MOVES", "BECAUSE", "THEN"]


def export_web(store: Path, out: Path) -> Path:
    data = {"generated": dt.date.today().isoformat(), "nodes": {}, "rels": {}}
    with G.open_store(store, read_only=True) as conn:
        used = {r["p"] for r in G.rows(conn, """
            MATCH (r:Release) WHERE (r)<-[:USES]-(:Stack) OR (r)<-[:MOVES]-(:Step) RETURN DISTINCT r.product AS p""")}
        keep = {name for name, spec in product_index().items() if spec.get("explorer") is not False} | used
        # the whole store's size, so the explorer can say what it loads (the core) against what the CLI uses (all)
        full = G.rows(conn, """MATCH (p:Product) WITH count(p) AS products MATCH (r:Release)
                               WITH products, count(r) AS releases RETURN products, releases""")[0]
        data["full"] = full
        names = set()
        for label in LABELS:
            rows = G.rows(conn, f"MATCH (n:{label}) RETURN properties(n) AS p ORDER BY n.name")
            nodes = [api._clean(r["p"]) for r in rows]
            if label == "Product":
                nodes = [n for n in nodes if n["name"] in keep]
            elif label == "Release":
                nodes = [n for n in nodes if n.get("product") in keep]
            names |= {n["name"] for n in nodes}
            data["nodes"][label] = nodes
        for rtype in REL_TYPES:
            rows = G.rows(conn, f"""
                MATCH (a)-[r:{rtype}]->(b)
                RETURN labels(a)[0] AS al, a.name AS a, labels(b)[0] AS bl, b.name AS b, properties(r) AS p""")
            groups: dict[str, list] = {}
            for r in rows:
                if r["a"] not in names or r["b"] not in names:
                    continue
                key = f"{r['al']}>{r['bl']}"
                item = {"a": r["a"], "b": r["b"]}
                if r["p"]:
                    item["p"] = api._clean(r["p"])
                groups.setdefault(key, []).append(item)
            data["rels"][rtype] = groups
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False))
    return out
