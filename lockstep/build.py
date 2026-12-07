"""Build the Lockstep compatibility graph from data/raw/ into a Relate store.

Graph model
-----------
(:Product {name, title, kind, ecosystem, page})
(:Release {name, product, cycle, latest, released, eol, lts, codename, body})
(:Release)-[:RELEASE_OF]->(:Product)
(:Release)-[:NEXT]->(:Release)                 next cycle of the same product
(:Release)-[:SHIPS {package, source, component}]->(:Release)
                                               an OS release ships a runtime or database
(:Release)-[:REQUIRES {spec, evidence, source}]->(:Product)
                                               a release declares a constraint on a product
(:Release)-[:COMPATIBLE_WITH {evidence, source}]->(:Release)
                                               the constraint holds for that concrete release
(:Product)-[:REPLACED_BY {note, source}]->(:Product)
(:Release)-[:UNDECLARED {declared, source}]->(:Release)
                                               the release's metadata allows the other release, but its
                                               classifiers do not declare it (newer than anything declared).
                                               The planner uses these only when no fully declared plan exists,
                                               and flags each step that relies on one.
"""
from __future__ import annotations

import json
import os
import re
import shutil
from pathlib import Path

import semantic_version
import yaml
from packaging.requirements import InvalidRequirement, Requirement
from packaging.specifiers import InvalidSpecifier, SpecifierSet
from packaging.version import InvalidVersion, Version

from .catalog import CURATED_DIR, RAW_DIR, STORE_DIR, load_catalog, product_index


def _v(s: str) -> Version:
    try:
        return Version(s)
    except InvalidVersion:
        return Version("0")


def _load(path: Path) -> dict:
    return json.loads(path.read_text())


def _range_text(cycles: list[str]) -> str:
    if not cycles:
        return "none"
    cycles = sorted(set(cycles), key=_v)
    return cycles[0] if len(cycles) == 1 else f"{cycles[0]}–{cycles[-1]}"


class GraphData:
    """Collects nodes and edges in plain Python before one bulk load."""

    def __init__(self) -> None:
        self.products: dict[str, dict] = {}
        self.releases: dict[str, dict] = {}
        self.next: list[dict] = []
        self.ships: list[dict] = []
        self.requires: list[dict] = []
        self.compat: list[dict] = []
        self.replaced_by: list[dict] = []
        self.undeclared: list[dict] = []
        self.fails: list[dict] = []  # pairs installed together that failed to import (data/curated/import-checks.yml)

    def release_name(self, product: str, cycle: str) -> str:
        return f"{product}-{cycle}"

    def releases_of(self, product: str) -> list[dict]:
        rs = [r for r in self.releases.values() if r["product"] == product]
        return sorted(rs, key=lambda r: _v(r["cycle"]))


# --------------------------------------------------------------------------
# Nodes
# --------------------------------------------------------------------------

def _add_eol_product(g: GraphData, name: str, spec: dict) -> None:
    raw = _load(RAW_DIR / "endoflife" / f"{spec['eol']}.json")
    g.products[name]["page"] = raw["page"]
    for r in raw["releases"]:
        cyc = r["cycle"]
        if _v(cyc) < _v(spec["since"]):
            continue
        if spec.get("lts_only") and not r["lts"]:
            continue
        rel = g.releases.setdefault(g.release_name(name, cyc), {
            "name": g.release_name(name, cyc), "product": name, "cycle": cyc,
        })
        rel.update({
            "latest": r["latest"] or rel.get("latest"),
            "released": r["released"],
            "eol": r["eol"],
            "lts": r["lts"],
            "codename": r.get("codename"),
            "eol_source": raw["page"],
        })


def _add_pypi_product(g: GraphData, name: str, spec: dict) -> dict[str, dict]:
    raw = _load(RAW_DIR / "pypi" / f"{name}.json")
    g.products[name]["page"] = raw["page"]
    # when each major first shipped, from PyPI's whole history (older than the graph's own releases)
    g.__dict__.setdefault("major_first", {})[name] = {int(k): v for k, v in (raw.get("major_first") or {}).items()}
    by_cycle = {}
    for c in raw["cycles"]:
        rel = g.releases.setdefault(g.release_name(name, c["cycle"]), {
            "name": g.release_name(name, c["cycle"]), "product": name, "cycle": c["cycle"],
            "eol": None, "lts": False,
        })
        # endoflife.date (when present) owns dates; PyPI fills the gaps
        rel.setdefault("released", c["released"])
        rel["latest"] = c["latest"]
        rel["registry_source"] = c["source"]
        by_cycle[c["cycle"]] = c
    if spec.get("eol"):
        # A split release line (3.15.1, 3.15.2) takes its dates from the line (3.15) on endoflife.date
        lines = {r["cycle"]: r for r in g.releases_of(name) if r["cycle"] not in by_cycle}
        for c in raw["cycles"]:
            line = lines.get(c.get("line"))
            if line and c["cycle"] != c.get("line"):
                rel = g.releases[g.release_name(name, c["cycle"])]
                for k in ("eol", "lts", "eol_source"):
                    rel[k] = line.get(k, rel.get(k))
        # Keep only cycles PyPI has, so every release carries registry data
        for rname in [r["name"] for r in g.releases_of(name)]:
            if g.releases[rname]["cycle"] not in by_cycle:
                del g.releases[rname]
    return by_cycle


def _add_npm_product(g: GraphData, name: str) -> dict[str, dict]:
    raw = _load(RAW_DIR / "npm" / f"{name}.json")
    g.products[name]["page"] = raw["page"]
    by_cycle = {}
    for c in raw["cycles"]:
        rel = g.releases.setdefault(g.release_name(name, c["cycle"]), {
            "name": g.release_name(name, c["cycle"]), "product": name, "cycle": c["cycle"],
            "eol": None, "lts": False, "released": None,
        })
        rel.update({"latest": c["latest"], "deprecated": c.get("deprecated"), "registry_source": c["source"]})
        by_cycle[c["cycle"]] = c
    # endoflife.date may track minor lines (Vue 2.7) where npm's are majors (2): a major ends with its newest minor line
    for cyc in by_cycle:
        rel = g.releases[g.release_name(name, cyc)]
        minors = [r for r in g.releases_of(name) if r["cycle"].startswith(cyc + ".") and r["cycle"] not in by_cycle]
        if rel.get("eol") is None and minors:
            last = max(minors, key=lambda r: _v(r["cycle"]))
            for k in ("eol", "eol_source", "lts"):
                if last.get(k) is not None:
                    rel[k] = last[k]
    # endoflife.date may list lines npm does not have (or the reverse): keep the npm ones
    for rname in [r["name"] for r in g.releases_of(name)]:
        if g.releases[rname]["cycle"] not in by_cycle:
            del g.releases[rname]
    return by_cycle


# --------------------------------------------------------------------------
# Edges
# --------------------------------------------------------------------------

def _python_compat(c: dict, py: dict) -> tuple[bool, str]:
    """Does a PyPI release cycle support a Python cycle? Returns (ok, evidence)."""
    cyc = py["cycle"]
    major, minor = (int(x) for x in cyc.split("."))
    spec = c.get("requires_python")
    if spec:
        try:
            if not SpecifierSet(spec.rstrip(", ")).contains(py.get("latest") or f"{cyc}.0", prereleases=True):
                return False, "requires_python"
        except InvalidSpecifier:
            pass
    cp = sorted(int(t[3:]) for t in c.get("wheel_tags", []) if t.startswith("cp3") and t[3:].isdigit())
    if cp and major == 3:
        if c.get("abi3"):
            return minor >= cp[0], "wheel"
        return minor in cp, "wheel"
    classifiers = c.get("python_classifiers") or []
    if classifiers:
        return cyc in classifiers, "classifier"
    return True, "requires_python"


def _python_undeclared(c: dict, py: dict) -> bool:
    """Not declared by classifiers, but newer than every declared Python and allowed by requires_python
    (pure-Python releases only: a binary package without a wheel cannot be installed)."""
    classifiers = c.get("python_classifiers") or []
    if not classifiers or any(t.startswith("cp3") for t in c.get("wheel_tags", [])):
        return False
    if _v(py["cycle"]) <= max(_v(x) for x in classifiers):
        return False
    spec = c.get("requires_python")
    if spec:
        try:
            return SpecifierSet(spec.rstrip(", ")).contains(py.get("latest") or f"{py['cycle']}.0", prereleases=True)
        except InvalidSpecifier:
            return True
    return True


def _django_undeclared(c: dict, target: dict) -> bool:
    """Django release newer than every declared one, and allowed by requires_dist."""
    declared = c.get("django_classifiers") or []
    if not declared or _v(target["cycle"]) <= max(_v(x) for x in declared):
        return False
    for d in c.get("requires_dist") or []:
        try:
            req = Requirement(d)
        except InvalidRequirement:
            continue
        if req.name.lower() == "django":
            return req.specifier.contains(target.get("latest") or f"{target['cycle']}.0", prereleases=True)
    return True


def _req_compat(c: dict, target_product: str, target: dict) -> tuple[bool, str, str] | None:
    """Does a PyPI release's requires_dist accept a release of another PyPI product?"""
    if target_product == "django" and c.get("django_classifiers"):
        return target["cycle"] in c["django_classifiers"], "classifier", "Django " + ", ".join(c["django_classifiers"])
    specs = []
    for d in c.get("requires_dist") or []:
        try:
            req = Requirement(d)
        except InvalidRequirement:
            continue
        if req.name.lower().replace("_", "-") == target_product:
            specs.append(req.specifier)
    if not specs:
        return None
    version = target.get("latest") or f"{target['cycle']}.0"
    ok = any(s.contains(version, prereleases=True) for s in specs)
    return ok, "requires_dist", " or ".join(str(s) or "any" for s in specs)


def _open_spec(c: dict, target_product: str) -> str | None:
    """c's requirement on target_product when it has no upper bound (MarkupSafe>=0.23, or no version at all), else None."""
    specs = []
    for d in c.get("requires_dist") or []:
        try:
            req = Requirement(d)
        except InvalidRequirement:
            continue
        if req.name.lower().replace("_", "-") == target_product:
            if any(s.operator in ("<", "<=", "==", "~=", "===") for s in req.specifier):
                return None
            specs.append(str(req.specifier) or "any")
    return " or ".join(specs) if specs else None


def _major_then(first: dict[int, str], when: str) -> int:
    """The newest major that had shipped by `when` (first: major -> date of its first release); -1 if none had."""
    return max((m for m, day in first.items() if day <= when), default=-1)


def _major(cycle: str) -> int | None:
    m = re.match(r"\d+", cycle)
    return int(m.group(0)) if m else None


NO_PYTHON = "nothing about Python: no requires_python, classifiers or wheels on PyPI"


def _declares_python(c: dict) -> bool:
    """Does a PyPI release say anything about which Python it runs on?"""
    return bool(c.get("requires_python") or c.get("python_classifiers") or c.get("wheel_tags"))


def _engines_spec(engines: str | None) -> semantic_version.NpmSpec | None:
    """An npm engines.node range, read as npm reads it (express 4: ">= 0.10.0", with a space after the operator);
    None when there is none, or it isn't a range (then it declares nothing)."""
    if not engines:
        return None
    text = re.sub(r"(>=|<=|>|<|=|\^|~)\s+(?=\d)", r"\1", engines.strip())
    try:
        return semantic_version.NpmSpec(text)
    except ValueError:
        return None


INSTALLERS = {"setuptools", "pip", "wheel", "hatchling"}


def _on_linux(marker) -> bool:
    """Does a platform-conditioned requirement apply on a Linux server? (Python-version markers count as yes.)"""
    text = str(marker)
    if not any(k in text for k in ("sys_platform", "platform_system", "os_name", "platform_machine")):
        return True
    env = {"sys_platform": "linux", "platform_system": "Linux", "os_name": "posix", "platform_machine": "x86_64",
           "python_version": "3.12", "python_full_version": "3.12.0", "implementation_name": "cpython",
           "platform_python_implementation": "CPython", "extra": ""}
    try:
        return marker.evaluate(env)
    except Exception:
        return True


def _add_requires(g: GraphData, a: dict, product: str, spec: str, evidence: str, source: str) -> None:
    g.requires.append({"from": a["name"], "to": product, "spec": spec, "evidence": evidence, "source": source})


def _add_compat(g: GraphData, a: dict, b: dict, evidence: str, source: str) -> None:
    g.compat.append({"from": a["name"], "to": b["name"], "evidence": evidence, "source": source})


def build_graph_data() -> GraphData:
    catalog = load_catalog()
    index = product_index(catalog)
    g = GraphData()
    for name, spec in index.items():
        g.products[name] = {
            "name": name, "title": spec["title"], "kind": spec["kind"], "ecosystem": spec["ecosystem"],
            "page": None, "upgrade_path": spec.get("upgrade_path") or ("next" if spec["kind"] == "os" else None),
            "upgrade_source": spec.get("upgrade_source"),
        }

    # Releases with lifecycle dates (OS, runtimes, databases, Django)
    for name, spec in index.items():
        if spec.get("eol"):
            _add_eol_product(g, name, spec)
    pypi = {name: _add_pypi_product(g, name, spec) for name, spec in catalog["pypi"].items()}
    npm = {name: _add_npm_product(g, name) for name in catalog["npm"]}

    # NEXT chains
    for name in index:
        rs = g.releases_of(name)
        for a, b in zip(rs, rs[1:]):
            g.next.append({"from": a["name"], "to": b["name"]})

    # OS SHIPS runtime/database
    ubuntu = _load(RAW_DIR / "distro" / "ubuntu.json")
    for rel in g.releases_of("ubuntu"):
        series = (rel.get("codename") or "").split(" ")[0].lower()
        for product, rec in (ubuntu["series"].get(series) or {}).items():
            comps = rec.get("components") or [None] * len(rec["versions"])
            for ver, pkg, comp in zip(rec["versions"], rec["packages"], comps):
                target = g.release_name(product, ver)
                if target in g.releases:
                    g.ships.append({"from": rel["name"], "to": target, "package": pkg, "source": rec["source"],
                                    "component": comp})
    debian = _load(RAW_DIR / "distro" / "debian.json")
    by_number = {v: k for k, v in debian["suite_versions"].items()}
    for rel in g.releases_of("debian"):
        suite = by_number.get(rel["cycle"])
        for product, rec in (debian["suites"].get(suite) or {}).items():
            for ver, pkg in zip(rec["versions"], rec["packages"]):
                target = g.release_name(product, ver)
                if target in g.releases:
                    g.ships.append({"from": rel["name"], "to": target, "package": pkg, "source": rec["source"]})

    pythons = g.releases_of("python")
    nodes = g.releases_of("nodejs")

    # PyPI constraints. Partners: the catalog's `requires`, plus every catalog product the package's own
    # requires_dist names (so requests checks urllib3 once both are in the catalog)
    def _wants(name: str, cycles: dict) -> list[str]:
        wants = list(index[name].get("requires", []))
        for c in cycles.values():
            for d in c.get("requires_dist") or []:
                try:
                    req = Requirement(d)
                except InvalidRequirement:
                    continue
                if req.marker is not None and "extra" in str(req.marker):
                    continue
                if req.marker is not None and not _on_linux(req.marker):
                    continue  # tzdata; sys_platform == "win32": every deployment here is Linux
                dep = req.name.lower().replace("_", "-").replace(".", "-")
                if dep in INSTALLERS:  # packaging artifacts in old install_requires, not runtime partners
                    continue
                if dep in pypi and dep != name and dep not in wants:
                    wants.append(dep)
        return wants

    def _needs(c: dict) -> list[str]:
        """What a release requires of packages outside the catalog (sqlparse, asgiref), to check a project's own pins."""
        out = []
        for d in c.get("requires_dist") or []:
            try:
                req = Requirement(d)
            except InvalidRequirement:
                continue
            if req.marker is not None and ("extra" in str(req.marker) or not _on_linux(req.marker)):
                continue
            dep = req.name.lower().replace("_", "-").replace(".", "-")
            if dep in pypi or dep in INSTALLERS or not (str(req.specifier) or req.marker is not None):
                continue
            out.append(f"{dep}{req.specifier}" + (f"; {req.marker}" if req.marker is not None else ""))
        return sorted(out)

    for name, cycles in pypi.items():
        wants = _wants(name, cycles)
        for cyc, c in cycles.items():
            a = g.releases.get(g.release_name(name, cyc))
            if a is None:
                continue
            a["needs"] = _needs(c) or None
            src = c["source"]
            if "python" in wants and not _declares_python(c):
                # nothing on PyPI says which Python it runs on (Flask-Bcrypt 0.7.1: no requires_python, classifiers or
                # wheels): a missing field is never a declaration, so each pair is UNDECLARED, and a step that needs
                # one says TEST. Its REQUIRES edge (evidence "none") keeps the pair in the planner's view
                for py in pythons:
                    g.undeclared.append({"from": a["name"], "to": py["name"], "source": src, "declared": NO_PYTHON})
                _add_requires(g, a, "python", "nothing about Python", "none", src)
            elif "python" in wants:
                ok_cycles, evidence = [], "requires_python"
                for py in pythons:
                    ok, ev = _python_compat(c, py)
                    if ok:
                        ok_cycles.append(py["cycle"])
                        _add_compat(g, a, py, ev, src)
                    elif _python_undeclared(c, py):
                        g.undeclared.append({"from": a["name"], "to": py["name"], "source": src,
                                             "declared": "Python " + ", ".join(c["python_classifiers"])})
                    evidence = ev if ev != "requires_python" else evidence
                spec_text = f"Python {_range_text(ok_cycles)}"
                _add_requires(g, a, "python", spec_text, evidence, src)
            for other in wants:
                if other in ("python", "postgresql", "nodejs") or other not in pypi:
                    continue
                ok_cycles, evidence, spec_text = [], None, None
                # A bare lower bound (Jinja2 2.10.1: MarkupSafe>=0.23) vouches for the majors that existed when the
                # release came out, not for later ones (MarkupSafe 2.1 removed what it imports): those are UNDECLARED
                then = None
                if _open_spec(c, other) is not None:
                    when = c.get("latest_released") or c.get("released")
                    first = getattr(g, "major_first", {}).get(other) or {}
                    if first and when:
                        # Flask-WTF 0.14.2 (2017) requires plain `Flask`: only Flask 0.x had shipped
                        then = _major_then(first, when)
                    else:
                        seen = [_major(b["cycle"]) for b in g.releases_of(other) if when and b.get("released")
                                and b["released"] <= when]
                        then = max((m for m in seen if m is not None), default=None)
                for b in g.releases_of(other):
                    res = _req_compat(c, other, b)
                    if res is None:
                        continue
                    ok, evidence, spec_text = res
                    mb = _major(b["cycle"])
                    if ok and evidence == "requires_dist" and then is not None and mb is not None and then < mb < 1990:
                        g.undeclared.append({"from": a["name"], "to": b["name"], "source": src,
                                             "declared": f"{index[other]['title']} {spec_text}, written when "
                                                         f"{then}.x was the newest"})
                        continue
                    if ok:
                        ok_cycles.append(b["cycle"])
                        _add_compat(g, a, b, evidence, src)
                    elif other == "django" and _django_undeclared(c, b):
                        g.undeclared.append({"from": a["name"], "to": b["name"], "source": src, "declared": spec_text})
                if evidence == "classifier":
                    _add_requires(g, a, other, spec_text, evidence, src)  # "Django 4.2, 5.0, 5.1"
                elif evidence:
                    _add_requires(g, a, other, f"{index[other]['title']} {_range_text(ok_cycles)} ({spec_text})", evidence, src)

    # Curated breaks that metadata doesn't declare (NumPy 2's ABI; psycopg2 2.9 with Django < 3.1): older release
    # lines of the dependants get the older releases only. Lines whose own metadata already caps it keep that evidence.
    curated = []  # a list: one product can have several breaks (Python 3.10's collections, Python 3.12's six)
    for path in sorted(CURATED_DIR.glob("*.yml")):
        doc = yaml.safe_load(path.read_text())
        if doc and "product" in doc:
            curated.append(doc)
    # the Node.js matrices and replacements: one document per product
    by_product = {doc["product"]: doc for doc in curated if "compat" in doc or "replaced_by" in doc}
    for cur in curated:
        target = cur["product"]
        if not cur.get("first_supporting") or target not in g.products:
            continue
        breaks_at = _v(cur["breaks_at"])
        new_lines = {b["name"] for b in g.releases_of(target) if _v(b["cycle"]) >= breaks_at}
        old_lines = [b for b in g.releases_of(target) if _v(b["cycle"]) < breaks_at]
        for pkg, first in cur["first_supporting"].items():
            for a in g.releases_of(pkg):
                if first.get("version") not in (None, "none") and _v(a.get("latest") or a["cycle"]) >= _v(first["version"]):
                    if cur.get("vouches"):
                        # the fact names the first release that works with the new lines (Matplotlib 3.8.4 with NumPy
                        # 2): a bare lower bound written before them no longer leaves that pair undeclared
                        for u in [u for u in g.undeclared if u["from"] == a["name"] and u["to"] in new_lines]:
                            g.undeclared.remove(u)
                            _add_compat(g, a, g.releases[u["to"]], cur["evidence"], first.get("source") or cur["source"])
                    continue
                allows_new = any(e["from"] == a["name"] and e["to"] in new_lines for e in g.compat) or \
                    any(u["from"] == a["name"] and u["to"] in new_lines for u in g.undeclared)
                has_req = any(r["from"] == a["name"] and r["to"] == target for r in g.requires)
                if has_req and not allows_new:
                    continue
                g.compat = [e for e in g.compat if not (e["from"] == a["name"] and e["to"] in new_lines)]
                # a known break is not "untested": no UNDECLARED edge either (Jinja2 2.10.1 on Python 3.10)
                g.undeclared = [u for u in g.undeclared if not (u["from"] == a["name"] and u["to"] in new_lines)]
                if not has_req:
                    for b in old_lines:
                        _add_compat(g, a, b, cur["evidence"], cur["source"])
                old_names = {b["name"] for b in old_lines}
                ok_cycles = sorted({g.releases[e["to"]]["cycle"] for e in g.compat
                                    if e["from"] == a["name"] and e["to"] in old_names}, key=_v)
                g.requires = [r for r in g.requires if not (r["from"] == a["name"] and r["to"] == target)]
                title = g.products[target]["title"]
                fixed = (f"{first['version']} is the first release for {title} {cur['breaks_at']})"
                         if first.get("version") not in (None, "none") else f"has no release for {title} {cur['breaks_at']})")
                _add_requires(g, a, target, f"{title} {_range_text(ok_cycles)} ({cur['reason']}; {g.products[pkg]['title']} " + fixed,
                              cur["evidence"], first.get("source") or cur["source"])

    # Breaking releases (data/curated/breaking.yml): the first release at or after each listed version
    for fact in yaml.safe_load((CURATED_DIR / "breaking.yml").read_text())["breaking"]:
        rel = next((r for r in g.releases_of(fact["product"]) if _v(r["cycle"]) >= _v(str(fact["at"]))), None)
        if rel is None:
            raise ValueError(f"breaking.yml: no {fact['product']} release at or after {fact['at']}")
        rel["breaking"], rel["breaking_source"] = fact["note"], fact["source"]

    # Django -> PostgreSQL / MySQL / MariaDB floors from the Django docs ("Django supports MySQL 8.0.11 and higher")
    floors = _load(RAW_DIR / "docs" / "django-databases.json")["floors"]
    anchors = {"postgresql": "#postgresql-notes", "mysql": "#mysql-notes", "mariadb": "#mariadb-notes"}
    for cyc, f in floors.items():
        a = g.releases.get(g.release_name("django", cyc))
        if a is None:
            continue
        for db, anchor in anchors.items():
            if f"{db}_min" not in f or db not in g.products:
                continue
            raw = f[f"{db}_min"]
            # compare at release-line granularity: MySQL "8.0.11" covers the 8.0 line
            floor = _v(".".join(raw.split(".")[:2]))
            src = f["source"] + anchor
            title = g.products[db]["title"]
            _add_requires(g, a, db, f"{title} {raw} and higher", "django-docs", src)
            # "and higher" is a bare lower bound: it vouches for the releases out while the Django line was supported,
            # not for later ones (Django 2.1 ended on 2019-12-02, before PostgreSQL 13): those pairs are UNDECLARED
            until = a["eol"] if isinstance(a.get("eol"), str) else None
            out = [r for r in g.releases_of(db) if _v(r["cycle"]) >= floor]
            then = [r for r in out if not until or not r.get("released") or str(r["released"]) <= until]
            for r in out:
                if r in then:
                    _add_compat(g, a, r, "django-docs", src)
                else:
                    g.undeclared.append({"from": a["name"], "to": r["name"], "source": src,
                                         "declared": f"{title} {raw} and higher, written when {title} "
                                                     f"{then[-1]['cycle'] if then else raw} was the newest"})

    # npm engines -> Node.js (curated matrices override the engines field)
    for name, cycles in npm.items():
        cur = by_product.get(name)
        for cyc, c in cycles.items():
            a = g.releases[g.release_name(name, cyc)]
            ok_cycles = []
            if cur and cyc in cur.get("compat", {}):
                allowed = set(cur["compat"][cyc])
                for node in nodes:
                    if node["cycle"] in allowed:
                        ok_cycles.append(node["cycle"])
                        _add_compat(g, a, node, cur["evidence"], cur["source"])
                _add_requires(g, a, "nodejs", f"Node.js {_range_text(sorted(allowed, key=_v))}", cur["evidence"], cur["source"])
                continue
            engines = c.get("engines_node")
            said = _engines_spec(engines)
            if said is None:
                # bootstrap 4.6.2 has no engines field: that says nothing about Node.js 24, so each pair is UNDECLARED,
                # and a step that needs one says TEST (its REQUIRES edge, evidence "none", keeps it in the planner's view)
                why = (f"no Node.js range: its engines field is \"{engines}\"" if engines
                       else "nothing about Node.js: no engines field")
                for node in nodes:
                    g.undeclared.append({"from": a["name"], "to": node["name"], "source": c["source"], "declared": why})
                _add_requires(g, a, "nodejs", "nothing about Node.js" + (f" (engines \"{engines}\")" if engines else ""),
                              "none", c["source"])
                continue
            for node in nodes:
                if said.match(semantic_version.Version(node.get("latest") or f"{node['cycle']}.0.0")):
                    ok_cycles.append(node["cycle"])
                    _add_compat(g, a, node, "engines", c["source"])
            _add_requires(g, a, "nodejs", f"Node.js {engines} (engines)", "engines", c["source"])
    for name, cur in by_product.items():
        rb = cur.get("replaced_by")
        if rb:
            g.replaced_by.append({"from": name, "to": rb["product"], "note": rb["note"], "source": rb["source"]})

    # Human-readable body for each release (shown in the markdown vault)
    for rel in g.releases.values():
        title = g.products[rel["product"]]["title"]
        bits = [f"{title} {rel['cycle']}" + (" (LTS)" if rel.get("lts") else "")]
        if rel.get("latest"):
            bits.append(f"latest patch {rel['latest']}")
        if rel.get("released"):
            bits.append(f"released {rel['released']}")
        if rel.get("eol"):
            bits.append(f"end of life {rel['eol']}")
        rel["body"] = ", ".join(bits) + "."
        if rel.get("breaking"):
            rel["body"] += f" Breaking release: {rel['breaking']} ({rel['breaking_source']})."
    # Pairs that were installed together and failed to import (scripts/import_matrix.py, lockstep verify): whatever
    # the metadata says, the graph keeps a FAILS_WITH edge with the error in place of the edge that allowed them
    checks = CURATED_DIR / "import-checks.yml"
    if checks.exists():
        for fact in (yaml.safe_load(checks.read_text()) or {}).get("facts") or []:
            a, b = fact["from"], fact["to"]
            if a not in g.releases or b not in g.releases:
                continue
            g.compat = [e for e in g.compat if not (e["from"] == a and e["to"] == b)]
            g.undeclared = [u for u in g.undeclared if not (u["from"] == a and u["to"] == b)]
            g.fails.append({"from": a, "to": b, "error": fact["error"], "checked": str(fact.get("checked", "")),
                            "python": str(fact.get("python", "")), "source": "data/curated/import-checks.yml"})
    return g


# --------------------------------------------------------------------------
# Load into Relate
# --------------------------------------------------------------------------

LOAD_STATEMENTS = [
    ("products", """
        UNWIND $rows AS row
        CREATE (:Product {name: row.name, title: row.title, kind: row.kind,
                          ecosystem: row.ecosystem, page: row.page,
                          upgrade_path: row.upgrade_path, upgrade_source: row.upgrade_source})"""),
    ("releases", """
        UNWIND $rows AS row
        MATCH (p:Product {name: row.product})
        CREATE (r:Release {name: row.name, product: row.product, cycle: row.cycle,
                           latest: row.latest, lts: coalesce(row.lts, false),
                           codename: row.codename, body: row.body,
                           eol_source: row.eol_source, registry_source: row.registry_source,
                           deprecated: row.deprecated, breaking: row.breaking, breaking_source: row.breaking_source,
                           needs: row.needs,
                           released: CASE WHEN row.released IS NULL THEN null ELSE date(row.released) END,
                           eol: CASE WHEN row.eol IS NULL THEN null ELSE date(row.eol) END})
        CREATE (r)-[:RELEASE_OF]->(p)"""),
    ("next", """
        UNWIND $rows AS row
        MATCH (a:Release {name: row.from}), (b:Release {name: row.to})
        CREATE (a)-[:NEXT]->(b)"""),
    ("ships", """
        UNWIND $rows AS row
        MATCH (a:Release {name: row.from}), (b:Release {name: row.to})
        CREATE (a)-[:SHIPS {package: row.package, source: row.source, component: row.component}]->(b)"""),
    ("requires", """
        UNWIND $rows AS row
        MATCH (a:Release {name: row.from}), (p:Product {name: row.to})
        CREATE (a)-[:REQUIRES {spec: row.spec, evidence: row.evidence, source: row.source}]->(p)"""),
    ("compat", """
        UNWIND $rows AS row
        MATCH (a:Release {name: row.from}), (b:Release {name: row.to})
        CREATE (a)-[:COMPATIBLE_WITH {evidence: row.evidence, source: row.source}]->(b)"""),
    ("undeclared", """
        UNWIND $rows AS row
        MATCH (a:Release {name: row.from}), (b:Release {name: row.to})
        CREATE (a)-[:UNDECLARED {declared: row.declared, source: row.source}]->(b)"""),
    ("fails", """
        UNWIND $rows AS row
        MATCH (a:Release {name: row.from}), (b:Release {name: row.to})
        CREATE (a)-[:FAILS_WITH {evidence: 'import check', error: row.error, checked: row.checked, python: row.python,
                                 source: row.source}]->(b)"""),
    ("replaced_by", """
        UNWIND $rows AS row
        MATCH (a:Product {name: row.from}), (b:Product {name: row.to})
        CREATE (a)-[:REPLACED_BY {note: row.note, source: row.source}]->(b)"""),
]

SCHEMA = [
    "CREATE CONSTRAINT product_name IF NOT EXISTS FOR (p:Product) REQUIRE p.name IS UNIQUE",
    "CREATE CONSTRAINT release_name IF NOT EXISTS FOR (r:Release) REQUIRE r.name IS UNIQUE",
]


def load_into(conn, g: GraphData) -> dict[str, int]:
    for stmt in SCHEMA:
        try:
            conn.execute(stmt)
        except Exception:
            pass  # constraints are a nicety; markdown stores key by name anyway
    rows = {
        "products": list(g.products.values()),
        "releases": list(g.releases.values()),
        "next": g.next,
        "ships": g.ships,
        "requires": g.requires,
        "compat": g.compat,
        "replaced_by": g.replaced_by,
        "undeclared": g.undeclared,
        "fails": g.fails,
    }
    counts = {}
    for key, stmt in LOAD_STATEMENTS:
        batch = rows[key]
        for i in range(0, len(batch), 500):
            conn.execute(stmt, {"rows": batch[i:i + 500]})
        counts[key] = len(batch)
    return counts


def build_store(store: Path = STORE_DIR, keep_stacks: bool = True) -> dict[str, int]:
    """Rebuild the knowledge part of the store; stacks and plans are re-added by the caller."""
    import relate

    g = build_graph_data()
    if store.exists():
        shutil.rmtree(store)
    os.environ["RELATE_SNAPSHOT_FORMAT"] = "markdown"
    conn = relate.connect(str(store))
    try:
        counts = load_into(conn, g)
    finally:
        conn.close()
    return counts
