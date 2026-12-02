"""Add `major_first` (the upload date of each major version's first release, from PyPI's whole history) to
data/raw/pypi/*.json, leaving every other field as fetched. The build uses it to tell which majors a requirement with
no upper bound (Flask, Flask>=0.8) could have been written against, even when they predate the graph's own releases.
`lockstep fetch` records it from now on."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lockstep.fetch import RAW_DIR, get_json, major_first  # noqa: E402

for path in sorted((RAW_DIR / "pypi").glob("*.json")):
    doc = json.loads(path.read_text())
    if doc.get("major_first"):
        continue
    doc["major_first"] = major_first(get_json(doc["source"]))
    path.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    time.sleep(0.05)
    print(path.stem, flush=True)
