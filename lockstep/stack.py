"""A stack: the releases one application runs on, and who provides each one."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .catalog import product_index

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

    @property
    def os_product(self) -> str | None:
        for p in OS_PRODUCTS:
            if p in self.components:
                return p
        return None

    def to_yaml(self) -> str:
        comps = {}
        for p, c in self.components.items():
            comps[p] = c.cycle if c.provided_by == "self" or p in OS_PRODUCTS else {"cycle": c.cycle, "provided_by": c.provided_by}
        doc = {"name": self.name, "description": self.description, "source": self.source, "components": comps}
        return yaml.safe_dump(doc, sort_keys=False)


def load_stack(path: Path | str) -> Stack:
    doc = yaml.safe_load(Path(path).read_text())
    known = product_index()
    comps: dict[str, Component] = {}
    for product, value in (doc.get("components") or {}).items():
        if product not in known:
            raise ValueError(f"{path}: unknown product {product!r} (add it to data/catalog.yml)")
        if isinstance(value, dict):
            comps[product] = Component(str(value["cycle"]), value.get("provided_by", "self"))
        else:
            comps[product] = Component(str(value), "os" if product in OS_PRODUCTS else "self")
    return Stack(
        name=doc["name"],
        components=comps,
        description=doc.get("description", ""),
        source=doc.get("source", ""),
    )
