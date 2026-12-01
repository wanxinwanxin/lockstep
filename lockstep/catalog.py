"""Paths and the product catalog (data/catalog.yml)."""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
CURATED_DIR = DATA_DIR / "curated"
STORE_DIR = DATA_DIR / "store"
CATALOG_PATH = DATA_DIR / "catalog.yml"


def load_catalog() -> dict:
    return yaml.safe_load(CATALOG_PATH.read_text())


def product_index(catalog: dict | None = None) -> dict[str, dict]:
    """Flatten the catalog to {product: spec}, with kind and ecosystem filled in."""
    catalog = catalog or load_catalog()
    out: dict[str, dict] = {}
    for group, kind, eco in (
        ("os", "os", "os"),
        ("runtime", "runtime", "runtime"),
        ("database", "database", "database"),
        ("pypi", "library", "pypi"),
        ("npm", "tool", "npm"),
    ):
        for name, spec in (catalog.get(group) or {}).items():
            s = dict(spec)
            s.setdefault("kind", kind)
            s["ecosystem"] = eco
            s.setdefault("title", name)
            s.setdefault("cycle", "major" if eco == "npm" else "minor")
            out[name] = s
    return out
