"""Every intermediate stack of a saved Lockstep plan, as a CI matrix (see .github/workflows/plan-proof.yml).

  python proof/plan_states.py django-on-docker-2020 [--until 2027-12-01]

Replays the plan from the stack's start: one entry per deployed state (the start, then after each step), with
its Python and PostgreSQL versions and exact pip pins (each release line's newest patch, as the graph records it).
A last entry, "naive", is the plan's end state in a single deploy on the start's Python: the upgrade nobody
should try, expected to fail.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lockstep import api  # noqa: E402

PIP = {"django", "gunicorn", "psycopg2-binary", "psycopg2", "djangorestframework", "celery", "pillow", "whitenoise"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("stack")
    ap.add_argument("--until", default="2027-12-01")
    args = ap.parse_args()
    plan = api.plan(args.stack, dt.date.fromisoformat(args.until))
    if plan["problems"]:
        raise SystemExit("; ".join(plan["problems"]))
    names = set(plan["start"].values()) | {m["to"] for s in plan["steps"] for m in s["moves"]}
    rel = {r["name"]: r for r in api.cypher(
        "MATCH (r:Release) WHERE r.name IN $names RETURN r.name AS name, r.product AS product, r.cycle AS cycle, "
        "r.latest AS latest", {"names": sorted(names)})}

    def entry(n, label, state, python=None, expect="pass"):
        pins = sorted(f"{rel[r]['product']}=={rel[r]['latest']}" for r in state.values() if rel[r]["product"] in PIP)
        return {"n": n, "label": label, "python": python or rel[state["python"]]["cycle"],
                "postgresql": rel[state["postgresql"]]["cycle"], "pins": " ".join(pins), "expect": expect}

    state = dict(plan["start"])
    out = [entry("0", "start (2020)", state)]
    for s in plan["steps"]:
        for m in s["moves"]:
            old = next(p for p, r in state.items() if r == m["from"])
            del state[old]
            state[rel[m["to"]]["product"]] = m["to"]
        out.append(entry(str(s["n"]), f"step {s['n']}: {s['summary'].split(': ', 1)[-1]}", state))
    out.append(entry("naive", "naive: the end state in one deploy, on Python "
                     f"{rel[plan['start']['python']]['cycle']}", state, python=rel[plan["start"]["python"]]["cycle"],
                     expect="fail"))
    print(json.dumps({"include": out}))


if __name__ == "__main__":
    main()
