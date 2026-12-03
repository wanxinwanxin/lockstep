"""How much of what real repos pin can Lockstep check? Writes docs/coverage.md and docs/coverage.json.

  GITHUB_TOKEN=... .venv/bin/python scripts/coverage.py [--label before|after]

A package counts when a repo's manifests (requirements, pyproject, Pipfile, setup.cfg, package.json) declare it with a
version or a range. It is covered when the scan resolves that version to a release line in the graph. Packages outside
the catalog, and versions outside the graph's lines, are not covered.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lockstep.scan import ALIASES, scan_project  # noqa: E402

# Every real repo Lockstep has been tried on: the agent eval's tasks (proof repos included), the "try it" repos, and
# justdjango/django-ecommerce, the first repo scanned from outside the project
REPOS = [
    "testdrivenio/django-on-docker@19554beaf1", "wagtail/bakerydemo@7803f451d2",
    "testdrivenio/flask-on-docker@957eb97a1c", "testdrivenio/flask-react-aws@aa77294b5d",
    "testdrivenio/django-celery-project@c8d516ac6e", "CTFd/CTFd@2.5.0", "Netflix/dispatch@v20200702",
    "PostHog/posthog@1.10.0", "sahat/hackathon-starter@6.0.0", "wger-project/wger@2.0",
    "nsidnev/fastapi-realworld-example-app@9f1be60d9e", "miguelgrinberg/microblog@a975ef6486",
]
# Repos that played no part in choosing the catalog's packages (scripts/widen_catalog.py used REPOS): a fair test
HOLDOUT = [
    "taigaio/taiga-back@6.0.0", "healthchecks/healthchecks@v1.19.0", "mdn/django-locallibrary-tutorial@02132ec8ed",
    "gothinkster/flask-realworld-example-app@4b95fb2227", "gothinkster/node-express-realworld-example-app@ba04b70c31",
    "testdrivenio/fastapi-tdd-docker@ec51c24ec3",
]


def main() -> None:
    label = sys.argv[sys.argv.index("--label") + 1] if "--label" in sys.argv else "now"
    repos = HOLDOUT if label.startswith("holdout") else REPOS
    rows, missing = [], Counter()
    for spec in repos:
        st = scan_project(spec)
        pinned = sorted(k for k, v in st.declared.items() if v)
        covered = [k for k in pinned if (ALIASES.get(k[1], k[1]) in st.components)]
        for k in pinned:
            if k not in covered:
                missing[k] += 1
        rows.append({"repo": spec, "pinned": len(pinned), "covered": len(covered)})
        print(f"{spec:55} {len(covered):3} of {len(pinned):3}", flush=True)
    total = sum(r["pinned"] for r in rows)
    cov = sum(r["covered"] for r in rows)
    out_json = ROOT / "docs" / "coverage.json"
    data = json.loads(out_json.read_text()) if out_json.exists() else {}
    data[label] = {"repos": rows, "pinned": total, "covered": cov,
                   "top_uncovered": [{"ecosystem": e, "package": n, "repos": c} for (e, n), c in missing.most_common(60)]}
    out_json.write_text(json.dumps(data, indent=1) + "\n")
    print(f"covered {cov} of {total} pinned packages ({100 * cov / total:.0f}%) across {len(rows)} repos")
    if "before" in data:
        write_md(data)


COLUMNS = [("before", "Dec 1, before"), ("after", "Dec 1, widened"), ("plugins", "Dec 2, + plugins")]


def write_md(data: dict) -> None:
    cols = [(k, title) for k, title in COLUMNS if k in data]
    pct = lambda d: f"{d['covered']} of {d['pinned']} ({100 * d['covered'] / d['pinned']:.0f}%)"
    lines = ["# Coverage: how much of what real repos pin can Lockstep check?", "",
             "Measured by [`scripts/coverage.py`](../scripts/coverage.py). A package counts when a repo's manifests",
             "(requirements, pyproject, Pipfile, setup.cfg, package.json) declare it with a version or a range; it is",
             "covered when the scan resolves that version to a release line in the graph. Packages outside the catalog,",
             "and versions older than the graph's lines, are not covered. Transitive pins in pip-compiled requirements",
             "count too. Since Dec 2, plans also check pins outside the graph at each step, by their own PyPI metadata",
             "and with uv (docs/planner.md); covered here means the graph itself plans the package.", "",
             "| Repo | " + " | ".join(t for _, t in cols) + " |", "|---|" + "---|" * len(cols)]
    for repo in [r["repo"] for r in data[cols[0][0]]["repos"]]:
        cells = []
        for k, _ in cols:
            r = next(x for x in data[k]["repos"] if x["repo"] == repo)
            cells.append(f"{r['covered']} of {r['pinned']}")
        lines.append(f"| `{repo}` | " + " | ".join(cells) + " |")
    lines.append("| **All 12 repos** | " + " | ".join(f"**{pct(data[k])}**" for k, _ in cols) + " |")
    hcols = [(k, t) for k, t in COLUMNS if f"holdout-{k}" in data]
    if hcols:
        lines += ["", "## Holdout: repos that played no part in choosing the packages", "",
                  "Rule 1 of the widening used the 12 repos above, so their gain is flattering. These 6 2018–21 repos were",
                  "picked afterwards and measured with each catalog:", "",
                  "| Repo | " + " | ".join(t for _, t in hcols) + " |", "|---|" + "---|" * len(hcols)]
        for repo in [r["repo"] for r in data[f"holdout-{hcols[-1][0]}"]["repos"]]:
            cells = []
            for k, _ in hcols:
                r = next((x for x in data[f"holdout-{k}"]["repos"] if x["repo"] == repo), None)
                cells.append(f"{r['covered']} of {r['pinned']}" if r else "?")
            lines.append(f"| `{repo}` | " + " | ".join(cells) + " |")
        lines.append("| **All 6** | " + " | ".join(f"**{pct(data[f'holdout-{k}'])}**" for k, _ in hcols) + " |")
    last = data[cols[-1][0]]
    lines += ["", "The widening (`scripts/widen_catalog.py`) adds packages by rule, not by hand: on Dec 1 those pinned in",
              "at least 2 of these repos, the 100 most-downloaded PyPI packages, common Express and React dependencies,",
              "and Neo4j's drivers; on Dec 2 the 100 most-downloaded Django and Flask plugins that existed before 2022",
              "(their metadata names Django or Flask). Every edge still comes from the registries. Still uncovered, most",
              "common first:", "",
              ", ".join(f"{t['package']} ({t['repos']})" for t in last["top_uncovered"][:40])]
    (ROOT / "docs" / "coverage.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
