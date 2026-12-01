"""Markdown table of the plan-proof results (stdlib only): python3 proof/summary.py <results dir>"""
import json
import sys
from pathlib import Path

rows = [json.loads(p.read_text()) for p in Path(sys.argv[1]).glob("*.json")]
rows.sort(key=lambda r: (r["n"] == "naive", int(r["n"]) if r["n"].isdigit() else 0))
steps = [r for r in rows if r["n"] != "naive"]
ok = sum(r["outcome"] == "pass" for r in steps)
print(f"## Plan proof: testdrivenio/django-on-docker@19554beaf1\n\n**{ok} of {len(steps)} planned stacks deploy and run** "
      "(install, Django checks, migrations on the step's PostgreSQL, two pages served).\n")
print("| # | stack | Python | PostgreSQL | pins | expected | outcome |\n|---|---|---|---|---|---|---|")
for r in rows:
    mark = "✅" if (r["outcome"] == "pass") == (r["expect"] == "pass") else "❌"
    print(f"| {r['n']} | {r['label']} | {r['python']} | {r['postgresql']} | `{r['pins']}` | {r['expect']} | "
          f"{mark} {r['outcome']}: {r['detail'][:160]} |")
