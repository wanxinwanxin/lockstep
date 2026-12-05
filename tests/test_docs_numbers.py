"""The numbers the docs give, checked against the code and the data they describe, so a change to either that leaves
the docs stale fails here (a review found `prove` printing 1,080 edges over 87 steps where the docs said 1,054 over 86,
and breaking.yml listing 26 releases where the README said 24)."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from lockstep import api

ROOT = Path(__file__).resolve().parent.parent
PROVED = ["priya-shop", "dashboard-2022", "django-on-docker-2020", "bakerydemo-2021", "mlh-flask-starter", "albumy"]


def _text(rel: str) -> str:
    return (ROOT / rel).read_text()


def _num(s: str) -> int:
    return int(s.replace(",", ""))


def test_prove_totals_match_the_docs():
    # the six example plans CI proves (.github/workflows/plan-proof.yml)
    workflow = _text(".github/workflows/plan-proof.yml")
    assert " ".join(PROVED) in workflow
    res = [api.prove(s) for s in PROVED]
    edges, steps = sum(r["edges"] for r in res), sum(len(r["steps"]) for r in res)
    assert all(r["holds"] for r in res)
    for rel in ("README.md", "docs/cypher.md", "proof/RESULTS.md"):
        found = re.findall(r"([\d,]+) (?:requirement )?edges over (\d+) steps", _text(rel))
        assert found, rel
        assert all((_num(e), int(n)) == (edges, steps) for e, n in found), (rel, found, edges, steps)
    priya = res[0]
    assert re.search(rf"\({priya['edges']} edges, none unmet\)", _text("README.md"))


def test_breaking_count_matches_the_readme():
    n = len(yaml.safe_load(_text("data/curated/breaking.yml"))["breaking"])
    said = re.findall(r"`breaking\.yml`: (\d+) releases", _text("README.md"))
    assert said and all(int(x) == n for x in said), (said, n)


def test_plan_proof_numbers_agree():
    latest = json.loads(_text("proof/latest.json"))
    total = sum(r["deployed"] for r in latest["repos"])
    assert total == sum(r["stacks"] for r in latest["repos"])
    results = _text("proof/RESULTS.md")
    top = re.search(r"\*\*(\d+) of (\d+) planned stacks\*\*", results)
    assert top and (int(top[1]), int(top[2])) == (total, total)
    # each repo's row in the top table, and its details section, say what latest.json says
    details = dict(re.findall(r"## Details: (\S+)\n\n\*\*(\d+) of \d+ planned stacks deploy and run", results))
    for r in latest["repos"]:
        key = next(k for k in details if r["stack"].startswith(k))
        assert int(details[key]) == r["deployed"], (r["stack"], details[key])
        assert re.search(rf"\[{re.escape(r['repo'])}\][^\n]*\*\*{r['deployed']} of {r['stacks']}\*\*", results), r["repo"]
    assert sum(int(v) for v in details.values()) == total
    readme = _text("README.md")
    assert f"**{total} of {total}**" in readme
    # the details are from the latest run
    assert f"latest run, [{latest['run'].rsplit('/', 1)[1]}]" in results


@pytest.mark.skipif(sys.platform == "win32", reason="collects with a subprocess")
def test_test_count_matches_the_readme():
    out = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", str(ROOT / "tests")],
                         capture_output=True, text=True, cwd=ROOT).stdout
    n = int(re.search(r"(\d+) tests? collected", out)[1])
    said = re.findall(r"\((\d+) tests, offline", _text("README.md")) + re.findall(r"\b(\d+) tests\.", _text("README.md"))
    assert said and all(int(x) == n for x in said), (said, n)
