"""The numbers the docs give, checked against the code and the data they describe, so a change to either that leaves
the docs stale fails here (a review found `prove` printing 1,080 edges over 87 steps where the docs said 1,054 over 86,
and breaking.yml listing 26 releases where the README said 24)."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from lockstep import api

ROOT = Path(__file__).resolve().parent.parent
PROVED = ["priya-shop", "dashboard-2022", "django-on-docker-2020", "bakerydemo-2021", "mlh-flask-starter", "albumy"]


# a write-up kept outside this repo whose numbers should agree too (paths separated by os.pathsep; not set in CI)
ALSO = [Path(p) for p in os.environ.get("LOCKSTEP_DOCS_ALSO", "").split(os.pathsep) if p]


def _text(rel: str) -> str:
    return (ROOT / rel).read_text()


def _docs(*rels: str) -> list[tuple[str, str]]:
    """(name, text) of these files in the repo, and of the write-ups in LOCKSTEP_DOCS_ALSO, joined into single lines."""
    return [(r, " ".join(_text(r).split())) for r in rels] + [(str(p), " ".join(p.read_text().split())) for p in ALSO]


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
    # the words around the totals too (a README said "71 of 71 (what the 69 are...)", a write-up "the 37 bakerydemo
    # stacks ... the other 31" after bakerydemo's plan grew to 39)
    bakery = next(r["deployed"] for r in latest["repos"] if r["stack"].startswith("bakerydemo"))
    for name, text in _docs("README.md", "proof/RESULTS.md", "docs/planner.md"):
        assert all(int(x) == total for x in re.findall(r"what the (\d+) are", text)), name
        assert all(int(x) == bakery for x in re.findall(r"[Tt]he (\d+) bakerydemo stacks", text)), name
        assert all(int(x) == total - bakery for x in re.findall(r"bakerydemo stacks [^.]*?the other (\d+)", text)), name
        each = {total} | {r["deployed"] for r in latest["repos"]}  # the whole proof, or one repo's row
        assert all(int(a) == int(b) and int(a) in each for a, b in re.findall(r"(\d+) of (\d+) planned stacks", text)), name
    # the details are from the latest run
    assert f"latest run, [{latest['run'].rsplit('/', 1)[1]}]" in results


@pytest.mark.skipif(sys.platform == "win32", reason="collects with a subprocess")
def test_test_count_matches_the_readme():
    out = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", str(ROOT / "tests")],
                         capture_output=True, text=True, cwd=ROOT).stdout
    n = int(re.search(r"(\d+) tests? collected", out)[1])
    said = [(name, x) for name, text in _docs("README.md")
            for x in re.findall(r"\((\d+) tests, offline|\b(\d+) (?:pytest )?tests(?:\.| pass|, offline)", text)]
    said = [(name, int(a or b)) for name, (a, b) in said]
    assert said and all(x == n for _, x in said), (said, n)


def _sweep_totals(name: str) -> dict:
    rows = json.loads(_text(f"proof/claim-sweep/{name}"))
    return {k: sum(r.get(k, 0) for r in rows) for k in rows[0] if isinstance(rows[0][k], int) and k != "pass"}


def test_claim_sweep_numbers_match_the_results():
    """The README's and the docs' claim-sweep numbers are the results files' (proof/claim-sweep/results*.json): what
    deploys with no badge, safe (no badge and the app started), unverified (and why), carried over, flagged, false
    claims. The eleventh run (results.json, Dec 9, on main) gives the current numbers, and the tenth run's first contact
    (results-tenth-run.json, Dec 8), before the 23 were tuned on, stands beside them wherever they are evidence; its
    re-runs after the fixes it led to (results-rerun.json) are in the history, counted apart, then in place; a
    reviewer's two (results-reviewer.json) and the six other people chose (results-outside.json) never in the totals."""
    held, first, out = _sweep_totals("results.json"), _sweep_totals("results-tenth-run.json"), _sweep_totals("results-outside.json")
    rows = json.loads(_text("proof/claim-sweep/results.json"))
    tenth = json.loads(_text("proof/claim-sweep/results-tenth-run.json"))
    rerun = json.loads(_text("proof/claim-sweep/results-rerun.json"))
    listed = [line.split("#")[0].strip() for line in _text("proof/claim-sweep/repos.txt").splitlines()]
    listed = [x for x in listed if x]
    new = [x for x in listed[20:]]  # the 3 that joined on Dec 8, after the 20 of every run before
    total = lambda rs: {k: sum(r.get(k, 0) for r in rs) for k in rs[0] if isinstance(rs[0][k], int) and k != "pass"}
    orig = total([r for r in rows if r["repo"] not in new])
    first_orig = total([r for r in tenth if r["repo"] not in new])
    by = {r["repo"]: r for r in tenth}
    by.update({r["repo"]: r for r in rerun})
    after = total([by[t] for t in listed if t in by])
    after_orig = total([by[t] for t in listed if t in by and t not in new])
    assert len(listed) == 23 and len(rows) == 22 and len(tenth) == 22 and set(by) == set(listed)
    assert set(listed) - {r["repo"] for r in rows} == {"apryor6/flask_api_example@25bc34a38f"}  # not completed, named
    assert first["unbadged_fails"] == 1 and total(rerun)["unbadged_fails"] == 0 == after["unbadged_fails"]
    readme = " ".join(_text("README.md").split())
    # the limits sentence: this run, first contact beside it, the unverified reasons adding up
    m = re.search(r"the plan put no badge on (\d+) of (\d+) deploys: verify started the app at (\d+) \(\*\*safe\*\*\), "
                  r"(\d+) failed for a cause the plan brought \(\*\*(\d+) false claims?\*\*; on first contact, the tenth "
                  r"run, Dec 8: (\d+) among (\d+)\), (\d+) fail the way an earlier flagged deploy already did, and (\d+) "
                  r"are unverified: (.*?)\. The other (\d+) carry a badge", readme)
    assert m, "the README's claim-sweep sentence"
    assert [int(x) for x in m.group(1, 2, 3, 4, 5, 6, 7, 8, 9, 11)] == [
        held["unbadged"], held["deploys"], held["safe"], held["unbadged_fails"], held["unbadged_fails"],
        first["unbadged_fails"], first["unbadged"], held["unbadged_carried"], held["unverified"], held["flagged"]]
    assert sum(int(x) for x in re.findall(r"\((\d+)\)", m.group(10))) == held["unverified"]  # the reasons add up
    # the headline: this run's false claims beside what they are counted among, first contact's beside them
    m = re.search(r"\*\*(\d+) false claims? among the (\d+) deploys it left without a badge\*\*, of (\d+) on (\d+) of (\d+) "
                  r"repos \(one not completed: stopped twice by the memory guard\) in the eleventh claim sweep \(Dec 9, "
                  r"on today's code\): verify started the app at (\d+) of them \(\*\*safe\*\*\)\. These repos have been "
                  r"tuned on since their first contact, the tenth claim sweep \(Dec 8\), which found \*\*(\d+) false "
                  r"claims? among (\d+)\*\*: .*? The original 20 alone: (\d+) false claims? among (\d+), (\d+) safe "
                  r"\(first contact: (\d+) among (\d+)\)\. The other (\d+) carry a badge", readme)
    assert m and [int(x) for x in m.groups()] == [
        held["unbadged_fails"], held["unbadged"], held["deploys"], len(rows), len(listed), held["safe"],
        first["unbadged_fails"], first["unbadged"], orig["unbadged_fails"], orig["unbadged"], orig["safe"],
        first_orig["unbadged_fails"], first_orig["unbadged"], held["flagged"]], "the README's headline"
    cols = r"(\d+) \(\+(\d+) code\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) / (\d+) / (\d+) \|$"
    keys = ("deploys", "code_changes", "unbadged", "safe", "unverified", "unbadged_fails", "unbadged_carried", "flagged",
            "major_app_started", "major_app_fails", "major_not_checked")
    row = lambda t: [t[k] for k in keys]
    # the claim-sweep page: the eleventh run, then the repos reported apart
    docs = _text("docs/try-other-repos.md")
    flat = " ".join(docs.split())
    totals = re.findall(r"^\| \*\*Total\*\* \| \| \| " + cols, docs, re.M)
    assert [[int(x) for x in t] for t in totals] == [row(held), row(out), row(_sweep_totals("results-reviewer.json"))]
    got = re.findall(r"^\| \*\*The original 20 alone\*\* \(19 results\) \| \| \| " + cols, docs, re.M)
    assert [[int(x) for x in t] for t in got] == [row(orig)]
    assert "| `apryor6/flask_api_example@25bc34a38f` | Flask | stopped | not completed" in docs
    assert held["unbadged_fails"] == 0
    m = re.search(r"of (\d+) deploys, the plan put no badge on \*\*(\d+)\*\*\. Verify started the app at \*\*(\d+)\*\* of "
                  r"them \(\*\*safe\*\*\), and \*\*none failed for a cause the plan brought: 0 false claims\*\* \(on first "
                  r"contact, the tenth run: (\d+) among (\d+),.*?(\d+) fail the way an earlier flagged deploy already did", flat)
    assert m and [int(x) for x in m.groups()] == [held["deploys"], held["unbadged"], held["safe"], first["unbadged_fails"],
                                                  first["unbadged"], held["unbadged_carried"]]
    m = re.search(r"\*\*(\d+) are unverified\*\*.*?The other \*\*(\d+) are flagged\*\*.*?At the (\d+) with a MAJOR badge "
                  r"alone, the app started at (\d+), failed at (\d+) .*?wasn't checked at (\d+)", flat)
    assert m and [int(x) for x in m.groups()] == [held["unverified"], held["flagged"], held["major"],
                                                  held["major_app_started"], held["major_app_fails"], held["major_not_checked"]]
    m = re.search(r"\*\*The original 20 alone\*\* \(19 results; [^)]*\): (\d+) deploys, (\d+) with no badge, (\d+) safe, "
                  r"(\d+) false claims? \(on first contact, the tenth run: (\d+) among (\d+)\), (\d+) unverified, (\d+) "
                  r"carried over, (\d+) flagged", flat)
    assert m and [int(x) for x in m.groups()] == [orig["deploys"], orig["unbadged"], orig["safe"], orig["unbadged_fails"],
                                                  first_orig["unbadged_fails"], first_orig["unbadged"], orig["unverified"],
                                                  orig["unbadged_carried"], orig["flagged"]]
    m = re.search(r"of (\d+) deploys where it passed, the app started at (\d+) and failed at (\d+), in the eleventh run", flat)
    assert m and [int(x) for x in m.groups()] == [held["smoke_app_started"] + held["smoke_app_fails"],
                                                  held["smoke_app_started"], held["smoke_app_fails"]]
    m = re.search(r"\*\*On first contact, the tenth run\*\* \(Dec 8, on `9553318`; (\d+) of (\d+) repos.*?\): of (\d+) "
                  r"deploys, the plan put no badge on (\d+); verify started the app at (\d+) \(safe\), and \*\*(\d+) failed "
                  r"for a cause the plan brought: (\d+) false claims?\*\*.*?The original 20 alone: (\d+) false claims? "
                  r"among (\d+), (\d+) safe", flat)
    assert m and [int(x) for x in m.groups()] == [
        len(tenth), len(listed), first["deploys"], first["unbadged"], first["safe"], first["unbadged_fails"],
        first["unbadged_fails"], first_orig["unbadged_fails"], first_orig["unbadged"], first_orig["safe"]]
    # the history: the tenth run as it went on first contact, its re-runs after fixes, and the ninth run
    hist = _text("docs/history.md")
    hflat = " ".join(hist.split())
    totals = re.findall(r"^\| \*\*Total\*\* \| \| \| " + cols, hist, re.M)
    assert [[int(x) for x in t] for t in totals] == [row(first), row(total(rerun)), row(_sweep_totals("results-ninth-run.json"))]
    for label, want in ((r"\*\*The original 20 alone\*\* \(19 results\)", first_orig), (r"\*\*All 23, after fixes\*\* \(these 3 "
                        r"rows in place\)", after), (r"\*\*The original 20, after fixes\*\*", after_orig)):
        got = re.findall(r"^\| " + label + r" \| \| \| " + cols, hist, re.M)
        assert [[int(x) for x in t] for t in got] == [row(want)], label
    m = re.search(r"of (\d+) deploys, the plan put no badge on \*\*(\d+)\*\*\. Verify started the app at "
                  r"\*\*(\d+)\*\* of them \(\*\*safe\*\*\), and \*\*(\d+) failed for a cause the plan brought: (\d+) false "
                  r"claims?\*\*\..*?(\d+) fail the way an earlier flagged deploy already did", hflat)
    assert m and [int(x) for x in m.groups()] == [first["deploys"], first["unbadged"], first["safe"], first["unbadged_fails"],
                                                  first["unbadged_fails"], first["unbadged_carried"]]
    m = re.search(r"of (\d+) deploys where it passed, the app started at (\d+) and failed at (\d+), in the tenth run", hflat)
    assert m and [int(x) for x in m.groups()] == [first["smoke_app_started"] + first["smoke_app_fails"],
                                                  first["smoke_app_started"], first["smoke_app_fails"]]


def test_store_counts_match_the_docs_and_the_video():
    """Products, releases and edges, as the README, the explorer's export and the video's scenes give them, against the
    store; and the explorer's subset (its releases and `COMPATIBLE_WITH`, as the README gives them) against web/graph.json."""
    from lockstep import graph as G
    from lockstep.catalog import STORE_DIR
    with G.open_store(STORE_DIR, read_only=True) as conn:
        one = lambda q: G.rows(conn, q)[0]["n"]
        counts = {"products": one("MATCH (p:Product) RETURN count(p) AS n"),
                  "releases": one("MATCH (r:Release) RETURN count(r) AS n")}
        for t in ("COMPATIBLE_WITH", "UNDECLARED", "FAILS_WITH"):
            counts[t] = one(f"MATCH ()-[e:{t}]->() RETURN count(e) AS n")
    web = json.loads(_text("web/graph.json"))
    sub = {"releases": len(web["nodes"]["Release"]), "COMPATIBLE_WITH": sum(len(x) for x in web["rels"]["COMPATIBLE_WITH"].values())}
    full = {"products": counts["products"], "releases": counts["releases"], "compat": counts["COMPATIBLE_WITH"]}
    assert web["full"] == full, "web/graph.json is stale: lockstep export-web"
    assert json.loads(_text("video/scenes/data.json"))["graph"] == full, "the video's numbers: video/build_scenes.py"
    for name, text in _docs("README.md"):
        for t in ("COMPATIBLE_WITH", "UNDECLARED", "FAILS_WITH"):
            for x in re.findall(rf"([\d,]+) `{t}`", text):
                assert _num(x) in (counts[t], sub.get(t)), (name, t, x, counts[t])
        for x in re.findall(r"([\d,]+) (?:releases|release nodes)(?:,| and) [\d,]+ `COMPATIBLE_WITH`", text):
            assert _num(x) in (counts["releases"], sub["releases"]), (name, x)
        for x in re.findall(r"(\d+) products:", text):
            assert int(x) == counts["products"], (name, x)
        m = re.search(r"subset[^.]*?\(([\d,]+) releases, ([\d,]+) `COMPATIBLE_WITH`\)", text)
        assert m is None or (_num(m[1]), _num(m[2])) == (sub["releases"], sub["COMPATIBLE_WITH"]), (name, m and m.groups())


def test_second_crash_sweep_numbers_match_the_results():
    """docs/try-other-repos.md's Dec 7 crash sweep, against proof/crash-sweep/results.json (every run) and repos.txt."""
    from collections import Counter
    rs = json.loads(_text("proof/crash-sweep/results.json"))
    first, again = [r for r in rs if r["run"] == "first run"], [r for r in rs if r["run"] == "re-run"]
    eras = Counter(line.split("#")[1].split()[0] for line in _text("proof/crash-sweep/repos.txt").splitlines()
                   if "@" in line and not line.startswith("#"))
    flat = " ".join(_text("docs/try-other-repos.md").split())
    m = re.search(r"`lockstep check` on (\d+) more repos nobody tuned on.*? (\d+) at their last commit before 2021-07-01, "
                  r"(\d+) at their last before 2023-07-01, and (\d+) at their HEAD on Dec 7\..*?then (\d+) re-runs", flat)
    assert m and [int(x) for x in m.groups()] == [len(first), eras["old"], eras["mid"], eras["head"], len(again)]
    kinds = Counter(r["outcome"].split(" (")[0].split(":")[0] for r in first)
    m = re.search(r"No crash, no traceback and no false claim in (\d+) runs\.\*\* Of the (\d+) first runs, (\d+) ended with "
                  r"a plan, (\d+) with \"nothing the graph covers\".*?(\d+) with a one-line refusal, and (\d+) were stopped by "
                  r"the memory guard", flat)
    assert m and [int(x) for x in m.groups()] == [
        len(rs), len(first), kinds["plan"], kinds["nothing the graph covers"], kinds["refused in one line"],
        kinds["stopped by the runner's memory guard"]]
    assert not any(r["crash"] or r["traceback"] or r.get("false_claims") for r in rs)
    rerun = {r["repo"]: r for r in again}
    m = re.search(r"Planned now, as when only some are older: (\d+) deploys", flat)
    assert m and int(m[1]) == rerun["gothinkster/django-realworld-example-app@29c9d42831"]["deploys"]
    stopped = [r for r in first if r["outcome"].startswith("stopped")]
    before = [r["peak"]["mb"] for r in stopped if r["peak"]]
    after = [rerun[r["repo"]]["peak"]["mb"] for r in stopped]
    m = re.search(r"the four re-runs peaked at ([\d,]+) to ([\d,]+) MB, where the first runs had been stopped at ([\d,]+) to "
                  r"([\d,]+) MB", flat)
    assert len(stopped) == 4 and m and [_num(x) for x in m.groups()] == [min(after), max(after), min(before), max(before)]
    codes = Counter(r["code"] for r in rs)
    m = re.search(r"cf42f73 \((\d+) runs\), 2c7c4c6 \((\d+)\), 4914130 \((\d+)\), 9b7196e \((\d+)\) and dd747a2 \((\d+),", flat)
    assert m and [int(x) for x in m.groups()] == [codes[c] for c in ("cf42f73", "2c7c4c6", "4914130", "9b7196e", "dd747a2")]
    fixed = [r["peak"]["mb"] for r in rs if r["code"] in ("4914130", "9b7196e", "dd747a2") and r["peak"]]
    m = re.search(r"After the memory fix, no run peaked above ([\d,]+) MB\. (\w+) runs reached check's 10-minute limit", flat)
    assert m and _num(m[1]) == max(fixed) and {"Two": 2}[m[2]] == sum(bool(r.get("limit_hit")) for r in rs)
    m = re.search(r"redash's took (\d+) s in all", flat)
    assert m and int(m[1]) == rerun["getredash/redash@241dcfacd9"]["seconds"]
    redash = rerun["getredash/redash@241dcfacd9"]
    for name in ("README.md", "docs/limits.md"):
        m = re.search(r"getredash/redash, (\d+) components: (\d+) s in all in the Dec 7 crash sweep, so no step was "
                      r"installed", " ".join(_text(name).split()))
        assert m and int(m[2]) == redash["seconds"] and redash["limit_hit"] and int(m[1]) == 54, name
    import statistics
    took = [r["seconds"] for r in rs if r.get("seconds") is not None]
    listed = [x for x in _text("proof/crash-sweep/repos.txt").splitlines() if x.split("#")[0].strip()]
    m = re.search(r"The Dec 7 crash sweep's median, (\d+) s \((\d+) finished runs of its (\d+) repos\)",
                  " ".join(_text("README.md").split()))
    assert m and (int(m[1]), int(m[2]), int(m[3])) == (statistics.median(took), len(took), len(listed))


def test_run_times_and_repo_counts_name_their_runs():
    """Judge 25: "63 s" was the crash sweep's median (repos with little the graph covers finish in seconds), while full
    checks of 2018-2022 apps took 250 s and 604 s; and "30 cold repos", 32 listed and "33 finished runs" read as one
    count. Each number names its run: the eleventh claim sweep's full checks (results.json), the Dec 3 crash sweep's 30
    repos (its table), the Dec 7 one's 32 (its list) and 33 finished runs."""
    import statistics
    took = [r["seconds"] for r in json.loads(_text("proof/claim-sweep/results.json"))]
    readme, limits = " ".join(_text("README.md").split()), " ".join(_text("docs/limits.md").split())
    m = re.search(r"took a median of (\d+) s on the eleventh claim sweep's repos \((\d+) runs, Dec 9; (\d+) s to (\d+) s;", readme)
    assert m and [int(x) for x in m.groups()] == [statistics.median(took), len(took), min(took), max(took)]
    m = re.search(r"\*\*Time:\*\* a median of (\d+) s per repo on a 2-core machine in the last claim sweep", readme)
    assert m and int(m[1]) == statistics.median(took)  # the "What to expect on your repo" box
    m = re.search(r"a median of (\d+) s \((\d+) s to (\d+) s\) on the (\d+) finished runs of the Dec 9 claim sweep", limits)
    assert m and [int(x) for x in m.groups()] == [statistics.median(took), min(took), max(took), len(took)]
    docs = _text("docs/try-other-repos.md")
    first = docs[docs.index("## Crash sweep"):docs.index("### The second crash sweep")]
    dec3 = len(re.findall(r"^\| `", first, re.M))
    dec7 = len([x for x in _text("proof/crash-sweep/repos.txt").splitlines() if x.split("#")[0].strip()])
    m = re.search(r"(\d+) cold repos in two crash sweeps \((\d+) on Dec 3, (\d+) on Dec 7\)", readme)
    assert m and [int(x) for x in m.groups()] == [dec3 + dec7, dec3, dec7]
    m = re.search(r"on the (\d+) cold repos of the Dec 3 crash sweep", limits)
    assert m and int(m[1]) == dec3
    assert re.search(rf"on {dec3} public Django, Flask and FastAPI apps", " ".join(docs.split()))



def test_the_readme_names_every_temporary_folder_lockstep_makes():
    """check copies the store, verify builds a venv per step and both fetch the project's code into the temporary
    folder ($TMPDIR, else /tmp). Each run removes its own at the end; a run killed outright leaves them (a reviewer's
    two repos left 1.9 GB). "Where the data lives" names each prefix the code uses, and how to remove them."""
    prefixes = {m for p in (ROOT / "lockstep").glob("*.py")
                for m in re.findall(r'mkdtemp\(prefix="([\w-]+)"\)', p.read_text())}
    section = _text("README.md").split("## Where the data lives")[1].split("\n## ")[0]
    assert prefixes == {"lockstep-check-", "lockstep-verify-", "lockstep-project-"}
    assert all(f"`{p}*`" in section for p in sorted(prefixes)) and "TMPDIR" in section
    assert 'rm -rf "${TMPDIR:-/tmp}"/lockstep-*' in section
