"""A stack: the releases one application runs on, and who provides each one."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

import yaml
from packaging.version import InvalidVersion, Version

from .catalog import RAW_DIR, product_index

OS_PRODUCTS = ("ubuntu", "debian")


@dataclass
class Component:
    cycle: str
    provided_by: str = "self"  # "os": installed from the OS packages; "self": pip/npm/image/nvm


@dataclass
class Stack:
    name: str
    components: dict[str, Component]
    description: str = ""
    source: str = ""
    notes: list[str] = field(default_factory=list)
    # Versions older (or newer) than the graph covers: kept, never dropped; the plan moves each into the graph first
    unknown: dict[str, Component] = field(default_factory=dict)
    # Every PyPI requirement the project declares, as written (name -> "sqlparse==0.2.4"): the pinned file a plan's
    # resolver check installs, step by step. Empty for a stack written by hand: its components are the whole file.
    pins: dict[str, str] = field(default_factory=dict)
    # Requirements only in development sources (requirements/local.txt, Poetry's dev group): set aside by the planner
    dev: list[str] = field(default_factory=list)
    # Pins found only in a lock file (Pipfile.lock, poetry.lock), not in any manifest: a stale lock can't block a step
    lock_only: list[str] = field(default_factory=list)
    # npm packages only a JS lock file pins, not package.json, that a curated Node.js fact covers ("webpack@4.43.0",
    # under @vue/cli-service): not planned, but a Node.js step their known break falls on says TEST (pins.check_plan)
    npm_locked: list[str] = field(default_factory=list)
    # Settings a plan reads, as the project's settings set them ("CRISPY_TEMPLATE_PACK=bootstrap4"): scan.READ_SETTINGS
    settings: list[str] = field(default_factory=list)
    # What the scan assumed, said where a saved stack is planned (briancappello/flask-react-spa: a Python the repo
    # names nowhere): the scan's own notes, which a saved stack doesn't otherwise keep
    assumed: list[str] = field(default_factory=list)

    @property
    def os_product(self) -> str | None:
        for p in OS_PRODUCTS:
            if p in self.components:
                return p
        return None

    def to_yaml(self) -> str:
        comps = {}
        for p, c in {**self.components, **self.unknown}.items():
            comps[p] = c.cycle if c.provided_by == "self" or p in OS_PRODUCTS else {"cycle": c.cycle, "provided_by": c.provided_by}
        doc = {"name": self.name, "description": self.description, "source": self.source, "components": comps}
        if self.pins:
            doc["pins"] = sorted(self.pins.values())
        if self.dev:
            doc["dev"] = list(self.dev)
        if self.lock_only:
            doc["lock_only"] = list(self.lock_only)
        if self.npm_locked:
            doc["npm_locked"] = list(self.npm_locked)
        if self.settings:
            doc["settings"] = list(self.settings)
        return yaml.safe_dump(doc, sort_keys=False)


@lru_cache(maxsize=None)
def _pypi_cycles(product: str) -> tuple:
    path = RAW_DIR / "pypi" / f"{product}.json"
    if not path.exists():
        return ()
    return tuple(json.loads(path.read_text())["cycles"])


@lru_cache(maxsize=None)
def known_cycles(product: str) -> tuple[str, ...]:
    """Release lines the graph has for a product, read from data/raw (no store needed)."""
    spec = product_index().get(product)
    if not spec:
        return ()
    if spec["ecosystem"] == "pypi":
        return tuple(c["cycle"] for c in _pypi_cycles(product))
    if spec["ecosystem"] == "npm":
        path = RAW_DIR / "npm" / f"{product}.json"
        return tuple(c["cycle"] for c in json.loads(path.read_text())["cycles"]) if path.exists() else ()
    path = RAW_DIR / "endoflife" / f"{spec.get('eol', product)}.json"
    if not path.exists():
        return ()
    out = []
    for r in json.loads(path.read_text())["releases"]:
        try:
            if Version(r["cycle"]) < Version(spec["since"]):
                continue
        except InvalidVersion:
            continue
        if spec.get("lts_only") and not r["lts"]:
            continue
        out.append(r["cycle"])
    return tuple(out)


def resolve_cycle(product: str, value: str) -> str:
    """Map a pinned version or a release line to the graph's release node for it.

    Most PyPI release lines are one node ("2.8"). A line whose later patches drop a Python version is split
    into parts named by their last patch ("2.9.9", "2.9.10"): an exact pin maps to the part containing it,
    a bare line ("2.9") to its newest part.
    """
    cycles = _pypi_cycles(product)
    if not cycles:
        return value
    names = [c["cycle"] for c in cycles]
    if value in names:
        return value
    parts = [c for c in cycles if c.get("line") == value]
    if parts and value.count(".") <= 1:
        return parts[-1]["cycle"]  # a bare release line means its newest part
    try:
        v = Version(value)
    except InvalidVersion:
        return value
    for c in cycles:
        if Version(c.get("first", c["latest"])) <= v <= Version(c["latest"]):
            return c["cycle"]
    line = f"{v.major}.{v.minor}"
    parts = [c for c in cycles if c.get("line", c["cycle"]) == line]
    return parts[-1]["cycle"] if parts else value


def load_stack(path: Path | str) -> Stack:
    doc = yaml.safe_load(Path(path).read_text())
    known = product_index()
    comps: dict[str, Component] = {}
    unknown: dict[str, Component] = {}
    for product, value in (doc.get("components") or {}).items():
        if product not in known:
            raise ValueError(f"{path}: unknown product {product!r} (add it to data/catalog.yml)")
        if isinstance(value, dict):
            comp = Component(resolve_cycle(product, str(value["cycle"])), value.get("provided_by", "self"))
        else:
            comp = Component(resolve_cycle(product, str(value)), "os" if product in OS_PRODUCTS else "self")
        cycles = known_cycles(product)
        (unknown if cycles and comp.cycle not in cycles else comps)[product] = comp
    return Stack(
        name=doc["name"],
        components=comps,
        description=doc.get("description", ""),
        source=doc.get("source", ""),
        unknown=unknown,
        pins=pins_dict(doc.get("pins") or []),
        dev=list(doc.get("dev") or []),
        lock_only=list(doc.get("lock_only") or []),
        npm_locked=list(doc.get("npm_locked") or []),
        settings=list(doc.get("settings") or []),
    )


def pins_dict(lines) -> dict[str, str]:
    """["Django==3.0.7", ...] -> {"django": "Django==3.0.7"}, names normalized as the scanner does."""
    from packaging.requirements import InvalidRequirement, Requirement
    out = {}
    for line in lines:
        try:
            name = Requirement(line).name.lower().replace("_", "-").replace(".", "-")
        except InvalidRequirement:
            continue
        out[name] = line
    return out
