"""Markdown tables of the plan-proof results, one per repo (stdlib only): python3 proof/summary.py <results dir>"""
import json
import sys
from pathlib import Path

rows = [json.loads(p.read_text()) for p in Path(sys.argv[1]).glob("*.json")]
key = lambda r: (r["n"] == "naive", int(r["n"]) if r["n"].isdigit() else 0)
for stack in sorted({r.get("stack", "django-on-docker-2020") for r in rows}):
    rs = sorted([r for r in rows if r.get("stack", "django-on-docker-2020") == stack], key=key)
    steps = [r for r in rs if r["n"] != "naive"]
    ok = sum(r["outcome"] == "pass" for r in steps)
    print(f"## {stack}\n\n**{ok} of {len(steps)} planned stacks deploy and run.**\n")
    app = [r for r in steps if r.get("app_outcome")]
    if app:
        first = next((r for r in app if r["app_outcome"] != "pass"), None)
        print(f"The 2021 app's own code, unchanged, runs on {sum(r['app_outcome'] == 'pass' for r in app)} of {len(app)}"
              + (f"; first failure at {first['label']}: {first['app_detail'][:200]}" if first else "") + ".\n")
    print("| # | stack | Python | PostgreSQL | pins | expected | outcome |" + (" app unchanged |" if app else "")
          + "\n|---|---|---|---|---|---|---|" + ("---|" if app else ""))
    for r in rs:
        mark = "✅" if (r["outcome"] == "pass") == (r["expect"] == "pass") else "❌"
        line = (f"| {r['n']} | {r['label']} | {r['python']} | {r['postgresql']} | `{r['pins']}` | {r['expect']} | "
                f"{mark} {r['outcome']}: {r['detail'][:140]} |")
        if app:
            line += f" {r.get('app_outcome') or ''} {(r.get('app_detail') or '')[:100]} |"
        print(line)
    print()
