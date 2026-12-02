"""Backfill requirements PyPI's JSON API leaves out (stdlib + packaging; run with the project's venv).

  .venv/bin/python scripts/backfill_requires_dist.py

PyPI's JSON API takes a release's metadata from its first uploaded file. When the sdist went up before the wheels and
its metadata carries no Requires-Dist (alembic 1.7 to 1.12, django-axes, charset-normalizer, ...), the API shows no
requirements at all, and the graph had no edge from those releases: alembic 1.12 looked free of SQLAlchemy and
typing-extensions. For every release line in data/raw/pypi with no requirements, this reads the wheel's own METADATA
(lockstep.fetch.wheel_requires) and records what it says, with the wheel's file name as the source. Lines with no wheel
keep what the API said. The fetch does the same from now on.
"""
from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from lockstep.fetch import get_json, wheel_requires  # noqa: E402


def one(job):
    package, cycle = job
    try:
        files = get_json(f"https://pypi.org/pypi/{package}/{cycle['latest']}/json").get("urls") or []
    except Exception as exc:  # noqa: BLE001
        return job, None, str(exc)
    return job, wheel_requires(files), None


def main() -> None:
    raws = {p: json.loads(p.read_text()) for p in sorted((ROOT / "data" / "raw" / "pypi").glob("*.json"))}
    jobs = [(p.stem, c) for p, d in raws.items() for c in d.get("cycles") or [] if not c.get("requires_dist")]
    print(f"{len(jobs)} release lines with no requirements in the JSON API", flush=True)
    filled = errors = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        for (package, cycle), got, err in pool.map(one, jobs):
            if err:
                errors += 1
            elif got and got[0]:
                cycle["requires_dist"] = got[0]
                cycle["requires_python"] = cycle.get("requires_python") or got[1]
                cycle["requires_from"] = f"wheel METADATA ({got[2]})"
                filled += 1
    for p, d in raws.items():
        p.write_text(json.dumps(d, indent=1, sort_keys=True) + "\n")
    print(f"filled {filled}; {errors} errors; the rest have no wheel, or their wheel requires nothing")


if __name__ == "__main__":
    main()
