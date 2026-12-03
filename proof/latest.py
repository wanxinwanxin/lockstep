"""Summarize one plan-proof run into proof/latest.json (stdlib only), read by the README's numbers and the video card.

  python3 proof/latest.py <results dir> <run id>
"""
import json
import sys
from pathlib import Path

REPOS = {"django-on-docker-2020": "testdrivenio/django-on-docker@19554beaf1",
         "bakerydemo-2021": "wagtail/bakerydemo@7803f451d2",
         "mlh-flask-starter": "MLH/mlh-hackathon-flask-starter@94ce6a8fb7",
         "albumy": "greyli/albumy@dfb591fd50"}
# What earlier runs found, kept with the result they led to
FOUND = {"django-on-docker-2020": {
    "run": "https://github.com/wanxinwanxin/lockstep/actions/runs/46763491955", "deployed": 12, "stacks": 13,
    "found": "psycopg2 2.9 breaks Django 3.0 (Django ticket #32856), which neither package declares; now a curated fact"}}

rows = [json.loads(p.read_text()) for p in Path(sys.argv[1]).rglob("*.json")]
num = lambda r: int(r["n"]) if r["n"].isdigit() else 999
out = {"run": f"https://github.com/wanxinwanxin/lockstep/actions/runs/{sys.argv[2]}", "repos": []}
for stack, repo in REPOS.items():
    rs = sorted([r for r in rows if r.get("stack") == stack], key=num)
    steps = [r for r in rs if r["n"] != "naive"]
    naive = next((r for r in rs if r["n"] == "naive"), None)
    entry = {"stack": stack, "repo": repo, "deployed": sum(r["outcome"] == "pass" for r in steps), "stacks": len(steps),
             "naive": ("fails to install: " + naive["detail"][:90]) if naive and naive["outcome"] == "fail" else "installed"}
    app = [r for r in steps if r.get("app_outcome")]
    if app:
        first = next((r for r in app if r["app_outcome"] != "pass"), None)
        entry["app"] = {"runs_unchanged": sum(r["app_outcome"] == "pass" for r in app), "of": len(app),
                        "first_failure": first and {"step": first["n"], "label": first["label"], "detail": first["app_detail"][:160]}}
    if stack in FOUND:
        entry["first_run"] = FOUND[stack]
    out["repos"].append(entry)
Path(__file__).with_name("latest.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
