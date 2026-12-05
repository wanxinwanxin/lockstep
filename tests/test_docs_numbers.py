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


def _sweep_totals(name: str) -> dict:
    rows = json.loads(_text(f"proof/claim-sweep/{name}"))
    return {k: sum(r.get(k, 0) for r in rows) for k in rows[0] if isinstance(rows[0][k], int) and k != "pass"}


def test_claim_sweep_numbers_match_the_results():
    """The README's and the docs' claim-sweep numbers are the results files' (proof/claim-sweep/results*.json): what
    deploys with no badge, safe (no badge and the app started), unverified (and why), carried over, flagged, false
    claims."""
    held, out = _sweep_totals("results.json"), _sweep_totals("results-outside.json")
    readme = " ".join(_text("README.md").split())
    m = re.search(r"the plan put no badge on (\d+) of (\d+) deploys: verify started the app at (\d+) \(\*\*safe\*\*\), none "
                  r"failed for a cause the plan brought \(\*\*(\d+) false claims\*\*\), (\d+) fail the way an earlier "
                  r"flagged deploy already did, and (\d+) are unverified: (.*?)\. The other (\d+) carry a badge", readme)
    assert m, "the README's claim-sweep sentence"
    assert [int(x) for x in m.group(1, 2, 3, 4, 5, 6, 8)] == [
        held["unbadged"], held["deploys"], held["safe"], held["unbadged_fails"], held["unbadged_carried"],
        held["unverified"], held["flagged"]]
    assert sum(int(x) for x in re.findall(r"\((\d+)\)", m.group(7))) == held["unverified"]  # the reasons add up
    m = re.search(r"(\d+) false claims among their (\d+) deploys with no badge, (\d+) safe and (\d+) unverified", readme)
    assert m and [int(x) for x in m.groups()] == [out["unbadged_fails"], out["unbadged"], out["safe"], out["unverified"]]
    docs = _text("docs/try-other-repos.md")
    totals = re.findall(r"^\| \*\*Total\*\* \| \| \| (\d+) \(\+(\d+) code\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| "
                        r"(\d+) \| (\d+) / (\d+) / (\d+) \|$", docs, re.M)
    keys = ("deploys", "code_changes", "unbadged", "safe", "unverified", "unbadged_fails", "unbadged_carried", "flagged",
            "major_app_started", "major_app_fails", "major_not_checked")
    assert [[int(x) for x in t] for t in totals] == [[held[k] for k in keys], [out[k] for k in keys]]
    flat = " ".join(docs.split())
    m = re.search(r"of (\d+) deploys, the plan put no badge on \*\*(\d+)\*\*\. Verify started the app at "
                  r"\*\*(\d+)\*\* of them \(\*\*safe\*\*\), and \*\*none failed for a cause the plan brought: (\d+) false claims\*\*\. "
                  r"(\d+) fail the way an earlier flagged deploy already did", flat)
    assert m and [int(x) for x in m.groups()] == [held["deploys"], held["unbadged"], held["safe"], held["unbadged_fails"],
                                                  held["unbadged_carried"]]
    m = re.search(r"\*\*(\d+) are unverified\*\*.*?The other \*\*(\d+) are flagged\*\*.*?At the (\d+) with a MAJOR badge "
                  r"alone, the app started at (\d+), failed at (\d+) .*?wasn't checked at (\d+)", flat)
    assert m and [int(x) for x in m.groups()] == [held["unverified"], held["flagged"], held["major"],
                                                  held["major_app_started"], held["major_app_fails"], held["major_not_checked"]]
