"""Tests against the committed store (read-only) and a scratch copy for writes."""
from __future__ import annotations

import datetime as dt
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from lockstep import api
from lockstep import graph as G
from lockstep.catalog import ROOT, STORE_DIR
from lockstep.stack import resolve_cycle

UNTIL = dt.date(2027, 12, 1)
FIXTURE = ROOT / "tests" / "fixtures" / "old-app"

# Independent check: every REQUIRES edge between releases of a stack is met by COMPATIBLE_WITH
PROOF = """
UNWIND $state AS name
MATCH (a:Release {name: name})-[:REQUIRES]->(:Product)<-[:RELEASE_OF]-(b:Release)
WHERE b.name IN $state AND NOT (a)-[:COMPATIBLE_WITH]->(b)
RETURN a.name AS a, b.name AS b
"""


@pytest.fixture()
def scratch_store(tmp_path):
    dst = tmp_path / "store"
    shutil.copytree(STORE_DIR, dst, ignore=shutil.ignore_patterns(".relate.writer"))
    return dst


def test_graph_facts():
    with G.open_store(read_only=True) as conn:
        req = G.rows(conn, "MATCH (:Release {name: 'django-5.2'})-[r:REQUIRES]->(p:Product) RETURN p.name AS p, r.spec AS spec")
        assert {r["p"] for r in req} == {"python", "postgresql", "mysql", "mariadb"}
        ships = G.rows(conn, "MATCH (:Release {name: 'ubuntu-22.04'})-[:SHIPS]->(r) RETURN r.name AS r ORDER BY r")
        assert [r["r"] for r in ships] == ["mariadb-10.6", "mysql-8.0", "nodejs-12", "postgresql-14", "python-3.10"]
        # "Django supports MySQL 8.0.11 and higher" covers the whole 8.0 line
        ok = G.rows(conn, "MATCH (:Release {name: 'django-5.2'})-[:COMPATIBLE_WITH]->(m:Release {product: 'mysql'}) RETURN collect(m.cycle) AS m")
        assert "8.0" in ok[0]["m"] and "5.7" not in ok[0]["m"]
        # webpack 4's Node.js ceiling comes from the curated, cited fact, not from npm engines
        ok = G.rows(conn, "MATCH (:Release {name: 'webpack-4'})-[c:COMPATIBLE_WITH]->(n:Release) RETURN max(toInteger(n.cycle)) AS m, collect(DISTINCT c.evidence) AS ev")
        assert ok[0]["m"] == 16 and ok[0]["ev"] == ["issue-tracker"]


def test_resolve_cycle():
    assert resolve_cycle("psycopg2-binary", "2.8.5") == "2.8"
    assert resolve_cycle("psycopg2-binary", "2.9.5") == "2.9.6"
    assert resolve_cycle("psycopg2-binary", "2.9") == "2.9.13"
    assert resolve_cycle("django", "3.2.18") == "3.2"
    assert resolve_cycle("ubuntu", "20.04") == "20.04"


def test_why_django_52():
    res = api.why("priya-shop", "django=5.2")
    assert res["blocked"]
    blocked = {c["product"] for c in res["constraints"] if not c["satisfied"]}
    assert blocked == {"python", "postgresql"}
    first_os = {p: routes[0]["os_release"] for p, routes in res["os_routes"].items()}
    assert first_os == {"python": "ubuntu-22.04", "postgresql": "ubuntu-22.04"}
    assert any(d["release"] == "djangorestframework-3.12" and not d["still_ok"] for d in res["dependents"])


@pytest.mark.parametrize("stack", ["priya-shop", "django-on-docker-2020", "bakerydemo-2021"])
def test_plan_every_state_is_compatible(stack):
    plan = api.plan(stack, UNTIL)
    assert not plan["problems"]
    assert plan["steps"]
    state = dict(plan["start"])
    flagged = set()
    with G.open_store(read_only=True) as conn:
        for step in plan["steps"]:
            for mv in step["moves"]:
                old_product = next(p for p, r in state.items() if r == mv["from"])
                del state[old_product]
                state[mv["to"].rsplit("-", 1)[0]] = mv["to"]
            flagged |= {tuple(x) for x in step["untested"]}
            broken = G.rows(conn, PROOF, {"state": list(state.values())})
            # Pairs that already ran together at the start are tolerated by design;
            # pairs resting on an UNDECLARED edge must be flagged on the step that introduces them
            broken = [b for b in broken if not (b["a"] in plan["start"].values() and b["b"] in plan["start"].values())
                      and (b["a"], b["b"]) not in flagged]
            assert not broken, f"step {step['n']} leaves {broken}"
        assert state == plan["end"]
        # Goal: nothing past end of life on the goal date (OS-provided runtimes count their OS's date)
        status = G.rows(conn, """
            UNWIND $state AS name MATCH (r:Release {name: name}) RETURN r.name AS r, r.eol AS eol""",
                        {"state": list(state.values())})
    os_eol = {r["r"]: G.to_date(r["eol"]) for r in status if r["r"].startswith(("ubuntu", "debian"))}
    for r in status:
        eol = G.to_date(r["eol"])
        if eol is None:
            continue
        assert eol > UNTIL or any(o > UNTIL for o in os_eol.values()), r


def test_bakerydemo_needs_one_undeclared_pair():
    plan = api.plan("bakerydemo-2021", UNTIL)
    untested = [tuple(p) for s in plan["steps"] for p in s["untested"]]
    assert untested == [("django-storages-1.14", "django-5.2")]
    assert any("No fully declared plan exists" in n for n in plan["notes"])
    assert not any(s["lockstep"] for s in plan["steps"])


def test_priya_plan_shape():
    plan = api.plan("priya-shop", UNTIL)
    lock = [s for s in plan["steps"] if s["lockstep"]]
    assert len(lock) == 1
    assert {m["to"] for m in lock[0]["moves"]} == {"django-4.2", "djangorestframework-3.17"}
    os_steps = [s for s in plan["steps"] if s["action"] == "os-upgrade"]
    assert [s["moves"][0]["to"] for s in os_steps] == ["ubuntu-22.04", "ubuntu-24.04"]
    # Packages without Python 3.10 support move before the first OS upgrade
    first_os = os_steps[0]["n"]
    before = {m["to"].rsplit("-", 1)[0] for s in plan["steps"] if s["n"] < first_os for m in s["moves"]}
    assert {"gunicorn", "celery", "psycopg2-binary", "djangorestframework"} <= before
    # node-sass is replaced before Node.js moves past 14, and webpack 4 leaves before Node.js 17+
    names = [m["to"] for s in plan["steps"] for m in s["moves"]]
    assert names.index("sass-1.99") < names.index("nodejs-24")
    assert names.index("webpack-5") < names.index("nodejs-24")
    assert plan["end"]["nodejs"] == "nodejs-24" and plan["end"]["postgresql"] == "postgresql-16"


def test_scan_fixture():
    res = api.scan(str(FIXTURE), name="old-app")
    c = res["components"]
    assert c["ubuntu"] == {"cycle": "20.04", "provided_by": "os"}
    assert c["python"] == {"cycle": "3.8", "provided_by": "os"}
    assert c["django"]["cycle"] == "3.2"
    assert c["psycopg2"]["cycle"] == "2.8"  # the source-build package, not psycopg2-binary
    assert c["nodejs"]["cycle"] == "14"
    assert c["webpack"]["cycle"] == "4" and c["node-sass"]["cycle"] == "4"


def test_save_plan_and_mark_done(scratch_store):
    res = api.plan("priya-shop", UNTIL, save=True, store=scratch_store)
    assert res["saved_as"] == "priya-shop-plan"
    steps = api.steps("priya-shop", store=scratch_store)
    assert [s["n"] for s in steps] == list(range(1, len(res["steps"]) + 1))
    done = api.done("priya-shop", 1, store=scratch_store)
    assert done["moved"] == [{"old": "gunicorn-20.0", "new": "gunicorn-23.0"}]
    assert api.steps("priya-shop", store=scratch_store)[0]["status"] == "done"
    with G.open_store(scratch_store, read_only=True) as conn:
        why = G.rows(conn, "MATCH (:Step {name: 'priya-shop-plan-1'})-[b:BECAUSE]->(r:Release) RETURN r.name AS r")
    assert {"python-3.10"} <= {w["r"] for w in why}


def test_mcp_roundtrip():
    msgs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "t", "version": "0"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "lockstep_why", "arguments": {"stack": "priya-shop", "target": "django=5.2"}}},
        {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "lockstep_why", "arguments": {"stack": "nope", "target": "django=5.2"}}},
    ]
    proc = subprocess.run([sys.executable, "-m", "lockstep.mcp_server"], input="\n".join(json.dumps(m) for m in msgs) + "\n",
                          capture_output=True, text=True, cwd=ROOT, timeout=60)
    out = [json.loads(line) for line in proc.stdout.splitlines()]
    assert [o["id"] for o in out] == [1, 2, 3, 4]
    assert out[0]["result"]["serverInfo"]["name"] == "lockstep"
    assert "lockstep_plan" in {t["name"] for t in out[1]["result"]["tools"]}
    assert json.loads(out[2]["result"]["content"][0]["text"])["blocked"] is True
    assert out[3]["result"]["isError"] is True


@pytest.mark.skipif(shutil.which("node") is None, reason="needs Node.js")
def test_browser_planner_parity(tmp_path):
    """web/planner.js on Relate WebAssembly must give the same plans as lockstep/planner.py."""
    dump = tmp_path / "plans.json"
    dump.write_text(subprocess.run([sys.executable, "-m", "lockstep.parity_dump"], capture_output=True, text=True,
                                   cwd=ROOT, check=True).stdout)
    res = subprocess.run(["node", "web/test/parity.mjs", str(dump)], capture_output=True, text=True, cwd=ROOT, timeout=300)
    assert res.returncode == 0, res.stdout + res.stderr
