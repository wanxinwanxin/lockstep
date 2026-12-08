"""Dump the Python planner's plans for the browser parity check (web/test/parity.mjs).

  python -m lockstep.parity_dump [STORE] [STACK.yml ...]

Plans the example stacks (examples/*.yml) and any extra stack files, against STORE (default data/store).
Stacks come from the files, so stacks a person scanned or progress they marked in the store do not change the result.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

from . import api
from . import graph as G
from .catalog import ROOT, STORE_DIR
from .stack import load_stack

UNTIL = "2027-12-01"


def main() -> None:
    store = Path(sys.argv[1]) if len(sys.argv) > 1 else STORE_DIR
    plans = []
    from .catalog import product_index
    core = {n for n, spec in product_index().items() if spec.get("explorer") is not False}
    for path in sorted((ROOT / "examples").glob("*.yml")) + [Path(p) for p in sys.argv[2:]]:
        st = load_stack(path)
        if not set(st.components) <= core:
            continue  # not in the explorer's graph (the Flask starter, a CI proof target): nothing to compare there
        with G.open_store(store, read_only=True) as conn:
            p = api.plan_object(conn, st, dt.date.fromisoformat(UNTIL), {})
        plans.append({
            "stack": {"name": st.name, "components": {k: {"cycle": c.cycle, "provided_by": c.provided_by,
                                                          **api._pinned_in_part(st, k, c.cycle)}
                                                      for k, c in st.components.items()}},
            "steps": [{"summary": s.summary, "why": s.why, "safe": s.safe} for s in p.steps], "end": p.end,
        })
    json.dump({"until": UNTIL, "today": dt.date.today().isoformat(), "plans": plans}, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
