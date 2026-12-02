"""Add `latest_released` (upload date of each release line's latest patch) to data/raw/pypi/*.json, leaving every
other field as fetched. The build needs it to tell what a bare lower bound (MarkupSafe>=0.23) could have been
written against. `lockstep fetch` records it from now on."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lockstep.fetch import RAW_DIR, get_json  # noqa: E402

for path in sorted((RAW_DIR / "pypi").glob("*.json")):
    doc = json.loads(path.read_text())
    if all(c.get("latest_released") for c in doc["cycles"]):
        continue
    project = get_json(doc["source"])
    for c in doc["cycles"]:
        files = project["releases"].get(c["latest"]) or []
        c["latest_released"] = min(f["upload_time"] for f in files)[:10] if files else c["released"]
    path.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    time.sleep(0.05)
    print(path.stem, flush=True)
