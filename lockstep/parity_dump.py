"""Dump the Python planner's plans for the browser parity check (web/test/parity.mjs)."""
from __future__ import annotations

import datetime as dt
import json
import sys

from . import api
from . import graph as G

UNTIL = "2027-12-01"


def main() -> None:
    plans = []
    with G.open_store(read_only=True) as conn:
        names = [r["name"] for r in G.rows(conn, "MATCH (s:Stack) RETURN s.name AS name ORDER BY name")]
    for name in names:
        with G.open_store(read_only=True) as conn:
            st = api.load_stack(conn, name)
        p = api.plan(name, dt.date.fromisoformat(UNTIL))
        plans.append({
            "stack": {"name": name, "components": {k: {"cycle": c.cycle, "provided_by": c.provided_by} for k, c in st.components.items()}},
            "steps": p["steps"], "end": p["end"],
        })
    json.dump({"until": UNTIL, "today": dt.date.today().isoformat(), "plans": plans}, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
