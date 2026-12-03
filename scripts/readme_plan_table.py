"""Regenerate the priya-shop plan table in docs/planner.md from `lockstep plan --json`, so the two never drift.

  .venv/bin/python scripts/readme_plan_table.py
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
plan = json.loads(subprocess.run([str(ROOT / ".venv/bin/lockstep"), "plan", "priya-shop", "--until", "2027-12-01", "--json"],
                                 capture_output=True, text=True, check=True).stdout)
strip = lambda w: re.sub(r"\s*\((it )?declares .*?\)\.?$", "", w).rstrip(".")
rows = []
for st in plan["steps"]:
    first = strip(st["why"][0])
    extra = next((w for w in st["why"] if w.startswith("Why not")), None) or next((w for w in st["why"] if "stepping stone" in w), None)
    cell = first if not extra or strip(extra) == first else f"{first}. {strip(extra)}"
    if len(st["moves"]) > 1 and st["action"] == "upgrade" and not st["lockstep"]:
        # a merged deploy of independent bumps: lead with the bridge, the package that moves again later
        later = {m["to"].rsplit("-", 1)[0] for s2 in plan["steps"] if s2["n"] > st["n"] for m in s2["moves"]}
        bridge = next((m for m in st["moves"] if m["to"].rsplit("-", 1)[0] in later), None)
        if bridge:
            name = bridge["to"].rsplit("-", 1)[0]
            title = next((w.split(" does not")[0].removeprefix("Why not ").rsplit(" ", 1)[0] for w in st["why"]
                          if w.startswith("Why not") and name.split("-")[0] in w.lower().replace(" ", "")), None)
            hit = next((w for w in st["why"] if w.startswith("Why not") and title and w.removeprefix("Why not ").startswith(title)), None)
            if hit:
                cell = f"{len(st['moves'])} independent bumps in one deploy; the bridge: {strip(hit)}"
    summ = st["summary"].replace("Upgrade: ", "").replace("Upgrade the OS: ", "**OS:** ").replace("Replace: ", "Replace ")
    # the CLI's badge vocabulary (lockstep/cli.py _tags)
    flags = [f for f, on in (("LOCKSTEP", st["lockstep"]), ("BREAKING", st["breaking"]), ("MAJOR", st["major"]),
                             ("TEST (undeclared pair)", st["untested"]), ("BLOCKED", st["resolver"]["status"] == "blocked")) if on]
    rows.append(f"| {st['n']} | {summ} | {', '.join(flags)} | {cell} |")
table = ("| # | Step | Flags | Why now (first reason; `lockstep plan -v` shows them all) |\n|---|---|---|---|\n"
         + "\n".join(rows) + "\n\n")
readme = (ROOT / "docs" / "planner.md").read_text()
start = readme.index("| # | Step |")
end = readme.index("## How the planner works")
(ROOT / "docs" / "planner.md").write_text(readme[:start] + table + readme[end:])
print(f"{len(plan['steps'])} steps written")
