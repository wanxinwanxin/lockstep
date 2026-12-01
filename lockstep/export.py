"""Export the store for the browser explorer (web/graph.json).

The browser runs Relate compiled to WebAssembly in memory, so it cannot open
the markdown vault directly. This dumps every node and relationship with its
properties; web/app.js loads them back with UNWIND ... CREATE and then runs
the same Cypher the CLI runs.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from . import api
from . import graph as G

LABELS = ["Product", "Release", "Stack", "Plan", "Step"]
REL_TYPES = ["RELEASE_OF", "NEXT", "SHIPS", "REQUIRES", "COMPATIBLE_WITH", "UNDECLARED", "REPLACED_BY", "USES",
             "FOR", "HAS_STEP", "FROM", "MOVES", "BECAUSE", "THEN"]


def export_web(store: Path, out: Path) -> Path:
    data = {"generated": dt.date.today().isoformat(), "nodes": {}, "rels": {}}
    with G.open_store(store, read_only=True) as conn:
        for label in LABELS:
            rows = G.rows(conn, f"MATCH (n:{label}) RETURN properties(n) AS p ORDER BY n.name")
            data["nodes"][label] = [api._clean(r["p"]) for r in rows]
        for rtype in REL_TYPES:
            rows = G.rows(conn, f"""
                MATCH (a)-[r:{rtype}]->(b)
                RETURN labels(a)[0] AS al, a.name AS a, labels(b)[0] AS bl, b.name AS b, properties(r) AS p""")
            groups: dict[str, list] = {}
            for r in rows:
                key = f"{r['al']}>{r['bl']}"
                item = {"a": r["a"], "b": r["b"]}
                if r["p"]:
                    item["p"] = api._clean(r["p"])
                groups.setdefault(key, []).append(item)
            data["rels"][rtype] = groups
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False))
    return out
