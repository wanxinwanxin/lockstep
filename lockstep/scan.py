"""Read a project's files into a stack.

Works on a local directory or on a public GitHub repository at a ref
(`owner/repo@ref`, or a github.com URL). Reads:

  requirements*.txt, pyproject.toml, Pipfile     Python packages, requires-python
  runtime.txt, .python-version                   Python version
  package.json, .nvmrc, .node-version            npm packages, Node.js version
  Dockerfile*, docker-compose*.yml, compose*.yml base images: OS, Python, Node.js, PostgreSQL
  lockstep.yml                                   explicit overrides (a stack file)
"""
from __future__ import annotations

import json
import re
import tomllib
import urllib.request
from pathlib import Path

import yaml
from packaging.requirements import InvalidRequirement, Requirement
from packaging.version import InvalidVersion, Version

from .catalog import product_index
from .stack import Component, Stack, known_cycles, resolve_cycle

INTERESTING = re.compile(
    r"(^|/)(requirements[^/]*\.txt|requirements/[^/]+\.txt|pyproject\.toml|Pipfile|runtime\.txt|\.python-version|package\.json|"
    r"\.nvmrc|\.node-version|Dockerfile[^/]*|(docker-)?compose[^/]*\.ya?ml|lockstep\.ya?ml)$"
)
SKIP_DIRS = {"node_modules", ".venv", "venv", ".git", "dist", "build", "site-packages", "__pycache__", ".tox"}
MAX_DEPTH = 4

# Packages that share a release line (and constraints) with a catalog product
ALIASES = {"psycopg-binary": "psycopg", "psycopg-c": "psycopg"}

DEBIAN_CODENAMES = {"buster": "10", "bullseye": "11", "bookworm": "12", "trixie": "13"}
UBUNTU_CODENAMES = {"bionic": "18.04", "focal": "20.04", "jammy": "22.04", "noble": "24.04", "resolute": "26.04"}


# --------------------------------------------------------------------------
# collecting files
# --------------------------------------------------------------------------

def _github_ref(spec: str) -> tuple[str, str, str] | None:
    m = re.match(r"^(?:https?://github\.com/)?([\w.-]+)/([\w.-]+?)(?:\.git)?(?:@([\w./-]+)|/tree/([\w./-]+))?/?$", spec)
    if not m or Path(spec).exists():
        return None
    return m.group(1), m.group(2), m.group(3) or m.group(4) or "HEAD"


def _http(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "lockstep/0.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def collect_files(target: str) -> tuple[dict[str, str], str, str]:
    """Return ({relative path: text}, stack name, source description)."""
    gh = _github_ref(target)
    if gh:
        owner, repo, ref = gh
        tree = json.loads(_http(f"https://api.github.com/repos/{owner}/{repo}/git/trees/{ref}?recursive=1"))
        files = {}
        for entry in tree.get("tree", []):
            path = entry["path"]
            if entry["type"] != "blob" or path.count("/") >= MAX_DEPTH or not INTERESTING.search(path):
                continue
            if any(part in SKIP_DIRS for part in path.split("/")):
                continue
            files[path] = _http(f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}").decode("utf-8", "replace")
        return files, repo, f"https://github.com/{owner}/{repo}/tree/{ref}"
    root = Path(target).resolve()
    if not root.is_dir():
        raise SystemExit(f"{target}: not a directory or a GitHub owner/repo@ref")
    files = {}
    for path in root.rglob("*"):
        rel = path.relative_to(root).as_posix()
        if path.is_dir() or rel.count("/") >= MAX_DEPTH or not INTERESTING.search(rel):
            continue
        if any(part in SKIP_DIRS for part in rel.split("/")):
            continue
        try:
            files[rel] = path.read_text()
        except (UnicodeDecodeError, OSError):
            continue
    return files, root.name, str(root)


# --------------------------------------------------------------------------
# parsing
# --------------------------------------------------------------------------

class Findings:
    def __init__(self) -> None:
        self.index = product_index()
        self.found: dict[str, tuple[str, str, str]] = {}  # product -> (cycle, provided_by, where)
        self.notes: list[str] = []
        self.unknown: set[str] = set()

    def cycle_of(self, product: str, version: str) -> str | None:
        """The graph's release line for a version: the longest prefix the graph knows (9.6 before 9, 3.12 before 3)."""
        version = version.strip().lstrip("vV=^~<>! ")
        m = re.match(r"^(\d+)(?:\.(\d+))?", version)
        if not m:
            return None
        major_minor = f"{m.group(1)}.{m.group(2)}" if m.group(2) is not None else None
        known = known_cycles(product)
        if known:
            if major_minor and major_minor in known:
                return major_minor
            if m.group(1) in known:
                return m.group(1)
        if self.index[product]["cycle"] == "major" or major_minor is None:
            return m.group(1)
        return major_minor

    def add(self, product: str, version: str, where: str, provided_by: str = "self", strong: bool = True) -> None:
        product = ALIASES.get(product, product)
        if product not in self.index:
            self.unknown.add(product)
            return
        cycle = self.cycle_of(product, version)
        if not cycle:
            return
        if self.index[product]["ecosystem"] == "pypi":
            exact = re.match(r"^\d+(\.\d+)+", version.strip().lstrip("vV=^~<>! "))
            line = cycle
            cycle = resolve_cycle(product, exact.group(0) if exact else cycle)
            if exact and cycle != line:
                where = f"{where}, pins {exact.group(0)}, inside the {cycle} part of the {line} line"
        if product in self.found and not strong:
            return
        self.found[product] = (cycle, provided_by, where)


def _python_req(f: Findings, req_text: str, where: str) -> None:
    try:
        req = Requirement(req_text)
    except InvalidRequirement:
        return
    name = req.name.lower().replace("_", "-")
    name = ALIASES.get(name, name)
    if name not in f.index or f.index[name]["ecosystem"] != "pypi":
        f.unknown.add(name)
        return
    pinned = [s.version for s in req.specifier if s.operator in ("==", "===", "~=", ">=")]
    if pinned:
        exact = [s.version for s in req.specifier if s.operator in ("==", "===")]
        f.add(name, (exact or pinned)[0], where, strong=bool(exact))


def parse_requirements(f: Findings, path: str, text: str) -> None:
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line or line.startswith(("-", "git+", "http")):
            continue
        _python_req(f, line, path)


def parse_pyproject(f: Findings, path: str, text: str) -> None:
    try:
        doc = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        return
    proj = doc.get("project", {})
    for dep in proj.get("dependencies", []):
        _python_req(f, dep, path)
    rp = proj.get("requires-python")
    poetry = doc.get("tool", {}).get("poetry", {}).get("dependencies", {})
    for name, spec in poetry.items():
        if name.lower() == "python":
            rp = rp or (spec if isinstance(spec, str) else None)
            continue
        if isinstance(spec, dict):
            spec = spec.get("version", "")
        if isinstance(spec, str):
            m = re.search(r"\d+(\.\d+)*", spec)
            if m:
                f.add(name.lower(), m.group(0), path, strong=spec.strip().startswith(("=", "==")) or spec[0].isdigit())
    if rp:
        m = re.search(r"3\.\d+", rp)
        if m:
            f.add("python", m.group(0), path + " (requires-python)", strong=False)


def parse_pipfile(f: Findings, path: str, text: str) -> None:
    try:
        doc = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        return
    for section in ("packages", "dev-packages"):
        for name, spec in (doc.get(section) or {}).items():
            if isinstance(spec, dict):
                spec = spec.get("version", "")
            if isinstance(spec, str) and re.search(r"\d", spec):
                f.add(name.lower(), re.search(r"\d+(\.\d+)*", spec).group(0), path, strong=spec.startswith("=="))
    pv = (doc.get("requires") or {}).get("python_version")
    if pv:
        f.add("python", str(pv), path)


def _image(f: Findings, image: str, where: str) -> None:
    image = image.strip().strip('"\'')
    if "/" in image.split(":")[0] and not image.startswith("library/"):
        return
    name, _, tag = image.removeprefix("library/").partition(":")
    tag = tag.split("@")[0]
    if not tag:
        return
    if name in ("python", "node", "postgres", "mysql", "mariadb"):
        product = {"python": "python", "node": "nodejs", "postgres": "postgresql", "mysql": "mysql", "mariadb": "mariadb"}[name]
        f.add(product, tag, f"{where} (image {image})", provided_by="self")
        for code, number in DEBIAN_CODENAMES.items():
            if code in tag:
                f.add("debian", number, f"{where} (image {image})", provided_by="os")
    elif name == "ubuntu":
        f.add("ubuntu", UBUNTU_CODENAMES.get(tag, tag), f"{where} (image {image})", provided_by="os")
    elif name == "debian":
        number = DEBIAN_CODENAMES.get(tag.split("-")[0], tag)
        f.add("debian", number, f"{where} (image {image})", provided_by="os")


def parse_dockerfile(f: Findings, path: str, text: str) -> None:
    for line in text.splitlines():
        m = re.match(r"^\s*FROM\s+(?:--platform=\S+\s+)?(\S+)", line, re.I)
        if m and "$" not in m.group(1):
            _image(f, m.group(1), path)
    if re.search(r"apt(-get)?\s+install[^\n]*\bpython3\b", text) and "python" not in f.found:
        f.notes.append(f"{path}: Python comes from the OS packages")
        f.found["python"] = ("?", "os", path)
    for pkg, product in (("postgresql", "postgresql"), ("mysql-server", "mysql"), ("mariadb-server", "mariadb")):
        if re.search(rf"apt(-get)?\s+install[^\n]*\b{pkg}\b", text) and product not in f.found:
            f.found[product] = ("?", "os", path)


def parse_compose(f: Findings, path: str, text: str) -> None:
    try:
        doc = yaml.safe_load(text) or {}
    except yaml.YAMLError:
        return
    for svc in (doc.get("services") or {}).values():
        if isinstance(svc, dict) and isinstance(svc.get("image"), str):
            _image(f, svc["image"], path)


def parse_package_json(f: Findings, path: str, text: str) -> None:
    try:
        doc = json.loads(text)
    except json.JSONDecodeError:
        return
    for section in ("dependencies", "devDependencies"):
        for name, spec in (doc.get(section) or {}).items():
            if name not in f.index:
                f.unknown.add(name)
            elif f.index[name]["ecosystem"] == "npm" and isinstance(spec, str):
                m = re.search(r"\d+(\.\d+)*", spec)
                if m:
                    f.add(name, m.group(0), path)
    node = (doc.get("engines") or {}).get("node")
    if isinstance(node, str):
        m = re.search(r"\d+", node)
        if m:
            f.add("nodejs", m.group(0), path + " (engines)", strong=False)


def parse_version_file(f: Findings, path: str, text: str) -> None:
    value = text.strip().splitlines()[0] if text.strip() else ""
    if path.endswith("runtime.txt"):
        value = value.removeprefix("python-")
        f.add("python", value, path)
    elif path.endswith(".python-version"):
        f.add("python", value, path)
    else:
        f.add("nodejs", value.lstrip("v"), path)


def scan_project(target: str | Path, name: str | None = None) -> Stack:
    files, default_name, source = collect_files(str(target))
    f = Findings()
    override = None
    for path in sorted(files, key=lambda p: (p.count("/"), p)):
        text = files[path]
        base = path.rsplit("/", 1)[-1]
        if re.search(r"(^|/)(requirements[^/]*|requirements/[^/]+)\.txt$", path):
            parse_requirements(f, path, text)
        elif base == "pyproject.toml":
            parse_pyproject(f, path, text)
        elif base == "Pipfile":
            parse_pipfile(f, path, text)
        elif base.startswith("Dockerfile"):
            parse_dockerfile(f, path, text)
        elif re.match(r"(docker-)?compose.*\.ya?ml$", base):
            parse_compose(f, path, text)
        elif base == "package.json":
            parse_package_json(f, path, text)
        elif base in ("runtime.txt", ".python-version", ".nvmrc", ".node-version"):
            parse_version_file(f, path, text)
        elif base.startswith("lockstep.y"):
            override = yaml.safe_load(text) or {}
    comps = {}
    for product, (cycle, provided_by, where) in f.found.items():
        if cycle == "?":
            continue
        known = known_cycles(product)
        if known and cycle not in known:
            oldest = min(known, key=lambda c: Version(c))
            f.notes.append(f"{product} {cycle} ({where}) is not in the graph (it covers {oldest} and later); left out")
            continue
        comps[product] = Component(cycle, provided_by)
        f.notes.append(f"{product} {cycle} from {where}")
    kinds = {f.index[p]["ecosystem"] for p in comps}
    if "pypi" in kinds and "python" not in comps:
        f.notes.append("no Python version found (e.g. FROM python:slim), so Python compatibility is not checked; "
                       "set it in a lockstep.yml")
    if "npm" in kinds and "nodejs" not in comps:
        f.notes.append("no Node.js version found, so Node.js compatibility is not checked; set it in a lockstep.yml")
    if f.unknown:
        names = sorted(f.unknown)
        f.notes.append(f"{len(names)} packages not in the catalog, not checked: " + ", ".join(names[:12]) + (" …" if len(names) > 12 else ""))
    os_present = any(p in comps for p in ("ubuntu", "debian"))
    for product, (cycle, provided_by, where) in f.found.items():
        if cycle == "?" and provided_by == "os":
            f.notes.append(f"{product} comes from the OS packages ({where}); set its version in lockstep.yml")
    if override:
        for product, value in (override.get("components") or {}).items():
            if isinstance(value, dict):
                comps[product] = Component(str(value["cycle"]), value.get("provided_by", "self"))
            else:
                comps[product] = Component(str(value), "os" if product in ("ubuntu", "debian") else "self")
        f.notes.append("applied lockstep.yml overrides")
    if not os_present:
        f.notes.append("no OS found (the image or host OS is outside the catalog); runtimes are treated as self-installed")
    return Stack(name=name or override and override.get("name") or default_name, components=comps,
                 description=f"scanned from {source}", source=source, notes=f.notes)
