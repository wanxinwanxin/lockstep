"""Add `components` (main, universe, ...) to data/raw/distro/ubuntu.json, one per shipped package, from Launchpad's
published sources; nothing else changes. A runtime Ubuntu ships in universe is community-maintained, so the OS's support
period doesn't extend that runtime's end of life. `lockstep fetch` records it from now on."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lockstep.fetch import RAW_DIR, _launchpad_sources  # noqa: E402

path = RAW_DIR / "distro" / "ubuntu.json"
doc = json.loads(path.read_text())
cache: dict[str, list] = {}
for series, products in doc["series"].items():
    for product, rec in products.items():
        comps = []
        for pkg in rec["packages"]:
            src, ver = pkg.split(" ", 1)
            if src not in cache:
                cache[src] = _launchpad_sources(src)
            hit = next((e for e in cache[src] if e["distro_series_link"].rsplit("/", 1)[1] == series
                        and e["source_package_version"] == ver), None)
            comps.append(hit["component_name"] if hit else None)
        rec["components"] = comps
path.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
for series, products in sorted(doc["series"].items()):
    print(series, {p: r["components"] for p, r in products.items()})
