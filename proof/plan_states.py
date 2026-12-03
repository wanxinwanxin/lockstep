"""Every intermediate stack of Lockstep's plans for real repos, as one CI matrix (.github/workflows/plan-proof.yml).

  python proof/plan_states.py django-on-docker-2020 bakerydemo-2021 [--until 2027-12-01]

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

PIP = {"django", "gunicorn", "psycopg2-binary", "psycopg2", "djangorestframework", "celery", "pillow", "whitenoise",
       "wagtail", "django-storages"}
# How each example stack's real repo is checked out and run (proof/check_<check>.sh)
REPOS = {
    "django-on-docker-2020": {"repo": "testdrivenio/django-on-docker", "ref": "19554beaf1", "check": "django_on_docker"},
    "bakerydemo-2021": {"repo": "wagtail/bakerydemo", "ref": "7803f451d2", "check": "bakerydemo"},
    # a Flask app: installs each step's whole pin set (the lines the resolver checked), PostgreSQL as a service
    "mlh-flask-starter": {"repo": "MLH/mlh-hackathon-flask-starter", "ref": "94ce6a8fb7", "check": "flask_starter",
                          "all_pins": True},
    # a mock judge's Flask app (mock judge 6): planned through lockstep verify, so the plan carries the raises verify
    # found by installing (flask-whooshee, flask-moment), then create_app() and its pages at every step
    "albumy": {"repo": "greyli/albumy", "ref": "dfb591fd50", "check": "albumy", "all_pins": True, "verify": True},
}
DEFAULT_PG = "12"  # for a stack that names no PostgreSQL: the CI service still needs a version


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("stacks", nargs="+")
    ap.add_argument("--until", default="2027-12-01")
    args = ap.parse_args()
    out = []
    for stack in args.stacks:
        out += states(stack, args.until)
    print(json.dumps({"include": out}))


def states(stack: str, until: str) -> list[dict]:
    meta = dict(REPOS[stack])
    all_pins = meta.pop("all_pins", False)
    naive_expect = meta.pop("naive", "fail")
    if meta.pop("verify", False):  # install and import each step first; its tested raises go into the plan
        from lockstep.verify import verify
        v = verify(stack, dt.date.fromisoformat(until), progress=lambda t: print(t, file=sys.stderr))
        if v.get("error"):
            raise SystemExit(v["error"])
        plan, checks = v["plan"], v["checks"]
    else:
        plan = api.plan(stack, dt.date.fromisoformat(until), checks_out=True)
        checks = plan.pop("_checks")
    if plan["problems"]:
        raise SystemExit("; ".join(plan["problems"]))
    names = set(plan["start"].values()) | {m["to"] for s in plan["steps"] for m in s["moves"]}
    rel = {r["name"]: r for r in api.cypher(
        "MATCH (r:Release) WHERE r.name IN $names RETURN r.name AS name, r.product AS product, r.cycle AS cycle, "
        "r.latest AS latest", {"names": sorted(names)})}

    def entry(n, label, state, python=None, expect="pass", lines=None):
        if all_pins and lines is not None:
            pins = sorted(lines)
        else:
            pins = sorted(f"{rel[r]['product']}=={rel[r]['latest']}" for r in state.values() if rel[r]["product"] in PIP)
        pg = rel[state["postgresql"]]["cycle"] if "postgresql" in state else DEFAULT_PG
        return {"stack": stack, "id": f"{meta['check']}-{n}", "n": n, "label": label,
                "python": python or rel[state["python"]]["cycle"], "postgresql": pg,
                "pins": " ".join(pins), "expect": expect, **meta}

    state = dict(plan["start"])
    out = [entry("0", "start", state, lines=checks.get("start_lines"))]
    for s in plan["steps"]:
        for m in s["moves"]:
            old = next(p for p, r in state.items() if r == m["from"])
            del state[old]
            state[rel[m["to"]]["product"]] = m["to"]
        out.append(entry(str(s["n"]), f"step {s['n']}: {s['summary'].split(': ', 1)[-1]}", state,
                         lines=(checks["steps"].get(s["n"]) or {}).get("lines")))
    out.append(entry("naive", "naive: the end state in one deploy, on Python "
                     f"{rel[plan['start']['python']]['cycle']}", state, python=rel[plan["start"]["python"]]["cycle"],
                     expect=naive_expect, lines=(checks["steps"].get(plan["steps"][-1]["n"]) or {}).get("lines")
                     if plan["steps"] else None))
    return out


if __name__ == "__main__":
    main()
