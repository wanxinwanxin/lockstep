"""Read a project's files into a stack.

Works on a local directory or on a public GitHub repository at a ref
(`owner/repo@ref`, or a github.com URL). Reads:

  requirements*.txt, pyproject.toml (PEP 621, Poetry),  Python packages, requires-python
  setup.cfg, setup.py (install_requires, read as code,
  never run), Pipfile
  poetry.lock, Pipfile.lock, package-lock.json,        exact versions for packages the manifests give as ranges
  yarn.lock
  runtime.txt, .python-version                         Python version
  package.json, .nvmrc, .node-version                  npm packages, Node.js version
  Dockerfile*, *.Dockerfile, Containerfile,            base images (OS, Python, Node.js, databases), packages
  docker-compose*.yml, compose*.yml                    installed with apt or pip
  lockstep.yml                                         explicit overrides (a stack file)

Anything it cannot use (another ecosystem's manifest, an image outside the catalog, a range or an unpinned
package) becomes one note saying what was skipped and why.
"""
from __future__ import annotations

import ast
import json
import os
import re
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from configparser import ConfigParser, Error as ConfigError
from pathlib import Path

import yaml
from packaging.requirements import InvalidRequirement, Requirement
from packaging.specifiers import InvalidSpecifier, SpecifierSet
from packaging.version import InvalidVersion, Version

from .catalog import RAW_DIR, product_index
from .stack import Component, Stack, _pypi_cycles, known_cycles, resolve_cycle

INTERESTING = re.compile(
    r"(^|/)(requirements[^/]*\.txt|requirements/[^/]+\.txt|pyproject\.toml|setup\.cfg|setup\.py|Pipfile|Pipfile\.lock|poetry\.lock|"
    r"runtime\.txt|\.python-version|package\.json|package-lock\.json|yarn\.lock|\.nvmrc|\.node-version|"
    r"Dockerfile[^/]*|[^/]+\.Dockerfile|Containerfile|(docker-)?compose[^/]*\.ya?ml|lockstep\.ya?ml)$"
)
# Other requirement files (optional-requirements.txt, extra-requirements.txt): not the app's own, so not planned, but
# read for one note naming what they add (calibre-web's hid Flask-Dance, the reason for its SQLAlchemy <1.4 cap)
OPTIONAL_FILE = re.compile(r"(^|/)[^/]*requirements[^/]*\.txt$")
# Manifests of ecosystems outside the catalog: noted, never fetched or read
OTHER_ECOSYSTEMS = {
    "Gemfile": "Ruby", "go.mod": "Go", "pom.xml": "Java (Maven)", "build.gradle": "Java/Kotlin (Gradle)",
    "build.gradle.kts": "Kotlin (Gradle)", "composer.json": "PHP", "Cargo.toml": "Rust", "mix.exs": "Elixir",
    "pubspec.yaml": "Dart", "Package.swift": "Swift", "deps.edn": "Clojure", "project.clj": "Clojure",
}
SKIP_DIRS = {"node_modules", ".venv", "venv", ".git", "dist", "build", "site-packages", "__pycache__", ".tox",
             "tests", "test", "testing", "fixtures", "examples", "example", "samples", "docs", "vendor", "third_party",
             "bower_components", "jspm_packages", "vendors"}  # vendored front-end code: its manifests are not the app's
MAX_DEPTH = 5
# files that declare packages (not runtimes or images): with none, the scan names what it looked for
DEPENDENCY_FILE = re.compile(r"(^|/)(requirements[^/]*\.txt|requirements/[^/]+\.txt|pyproject\.toml|setup\.cfg|"
                             r"setup\.py|Pipfile|Pipfile\.lock|poetry\.lock|package\.json|package-lock\.json|"
                             r"yarn\.lock|lockstep\.ya?ml)$")
NO_DEPENDENCY_FILES = ("found no dependency files: the scan reads requirements*.txt and requirements/*.txt, "
                       "pyproject.toml, setup.py, setup.cfg, Pipfile, Pipfile.lock, poetry.lock, package.json, "
                       "package-lock.json, yarn.lock and lockstep.yml, at the top and up to "
                       f"{MAX_DEPTH - 1} folders down, outside test, docs, example, sample, fixture, virtualenv, "
                       "vendored and build folders")

# Packages that share a release line (and constraints) with a catalog product
ALIASES = {"psycopg-binary": "psycopg", "psycopg-c": "psycopg"}

DEBIAN_CODENAMES = {"stretch": "9", "buster": "10", "bullseye": "11", "bookworm": "12", "trixie": "13"}
UBUNTU_CODENAMES = {"xenial": "16.04", "bionic": "18.04", "focal": "20.04", "jammy": "22.04", "noble": "24.04",
                    "resolute": "26.04"}
NODE_CODENAMES = {"argon": "4", "boron": "6", "carbon": "8", "dubnium": "10", "erbium": "12", "fermium": "14",
                  "gallium": "16", "hydrogen": "18", "iron": "20", "jod": "22", "krypton": "24"}
IMAGES = {"python": "python", "node": "nodejs", "postgres": "postgresql", "mysql": "mysql", "mariadb": "mariadb"}
# non-official images whose tag starts with a catalog product's version
VENDOR_IMAGES = {"postgis/postgis": "postgresql", "bitnami/postgresql": "postgresql", "bitnami/mysql": "mysql",
                 "bitnami/mariadb": "mariadb", "bitnami/python": "python", "bitnami/node": "nodejs",
                 "circleci/python": "python", "circleci/node": "nodejs", "cimg/python": "python", "cimg/node": "nodejs"}
# apt package -> catalog product it provides
APT = {"python3": "python", "postgresql": "postgresql", "nodejs": "nodejs", "mysql-server": "mysql",
       "mariadb-server": "mariadb",
       # these depend on the OS's default python3 / nodejs, so installing them installs it too
       "python3-pip": "python", "python3-venv": "python", "python3-dev": "python", "python3-wheel": "python",
       "python3-setuptools": "python", "python3-full": "python", "python-is-python3": "python", "npm": "nodejs"}


class ScanError(ValueError):
    """A problem the user can act on (repo not found, rate limit, not a directory): printed as one line."""


# --------------------------------------------------------------------------
# collecting files
# --------------------------------------------------------------------------

def _github_ref(spec: str) -> tuple[str, str, str] | None:
    m = re.match(r"^(?:https?://github\.com/)?([\w.-]+)/([\w.-]+?)(?:\.git)?(?:@([\w./-]+)|/tree/([\w./-]+))?/?$", spec)
    if not m or Path(spec).exists():
        return None
    return m.group(1), m.group(2), m.group(3) or m.group(4) or "HEAD"


def _http(url: str, api: bool = False) -> bytes:
    headers = {"User-Agent": "lockstep/0.1"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if api and token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def commit_date(target: str) -> str | None:
    """The date of the commit a scan reads (YYYY-MM-DD), for the Python a repo that names none most likely ran: one
    GitHub API call; past its rate limit, the archive's newest file time (codeload stamps each file with the commit's
    time), if the scan read it; for a directory, its git log, only at a repository's root. None when unknown."""
    import datetime as dt
    gh = _github_ref(target)
    if gh:
        owner, repo, ref = gh
        try:
            doc = json.loads(_http(f"https://api.github.com/repos/{owner}/{repo}/commits/{urllib.parse.quote(ref)}",
                                   api=True))
            return str(doc["commit"]["committer"]["date"])[:10]
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError, TypeError):
            from .project import _COPIES
            got = _COPIES.get(f"https://github.com/{owner}/{repo}/tree/{ref}")
            times = [f.stat().st_mtime for f in got.rglob("*") if f.is_file()] if isinstance(got, Path) else []
            return dt.datetime.fromtimestamp(max(times), dt.timezone.utc).date().isoformat() if times else None
    root = Path(target)
    if not (root / ".git").exists():
        return None
    import subprocess
    try:
        out = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%cs"], capture_output=True, text=True,
                             timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout.strip() if re.match(r"^\d{4}-\d{2}-\d{2}$", out.stdout.strip()) else None


def _skipped_dir(path: str) -> bool:
    """Dependencies, build output, and test, docs or example trees (testkit-tests/, e2e-tests/): not the deployment."""
    return any(part in SKIP_DIRS or part.lower().startswith("test") or part.lower().endswith(("tests", "-test"))
               for part in path.split("/")[:-1])


def collect_files(target: str) -> tuple[dict[str, str], str, str, list[str]]:
    """Return ({relative path: text}, stack name, source description, notes)."""
    notes: list[str] = []
    other: dict[str, str] = {}
    gh = _github_ref(target)
    if gh:
        owner, repo, ref = gh
        try:
            tree = json.loads(_http(f"https://api.github.com/repos/{owner}/{repo}/git/trees/{ref}?recursive=1", api=True))
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 409, 422):
                raise ScanError(f"{owner}/{repo}@{ref}: not found on GitHub. Check the repository and the branch, tag "
                                "or commit; for a private repository, clone it and scan the directory") from None
            if exc.code in (403, 429):
                tree = None  # the API's 60 an hour without a token: read the repository's archive instead
            else:
                raise ScanError(f"GitHub answered HTTP {exc.code} for {owner}/{repo}@{ref}; clone it and scan the directory") from None
        except (urllib.error.URLError, TimeoutError) as exc:
            raise ScanError(f"could not reach GitHub ({getattr(exc, 'reason', exc)}); clone the repository and scan "
                            "the directory") from None
        if tree is None:
            # codeload, which has no API quota (verify fetches the project's code from it too): the same files
            from .project import root, use
            source = f"https://github.com/{owner}/{repo}/tree/{ref}"
            use(source)
            got = root()
            if isinstance(got, str):
                raise ScanError("GitHub API rate limit reached (60 requests an hour without a token), and the "
                                f"repository's archive couldn't be read either ({got}). Set GITHUB_TOKEN, or clone the "
                                "repository and scan the directory")
            files = _read_dir(got, other, notes)
            notes.append("GitHub's API is at its limit for this machine (60 requests an hour without a token), so the "
                         "files were read from the repository's archive")
            return _done(files, repo, source, other, notes)
        if tree.get("truncated"):
            notes.append("the repository is too big for one GitHub file listing, so some files may be missing; "
                         "clone it and scan the directory")
        files = {}
        for entry in tree.get("tree", []):
            path = entry["path"]
            if entry["type"] != "blob" or path.count("/") >= MAX_DEPTH or _skipped_dir(path):
                continue
            base = path.rsplit("/", 1)[-1]
            if base in OTHER_ECOSYSTEMS:
                other.setdefault(OTHER_ECOSYSTEMS[base], path)
                continue
            if not INTERESTING.search(path) and not _optional_file(path):
                continue
            try:
                # quoted: tutorial repos name folders with spaces ("Part-01 Django Models Views and Testing/...")
                files[path] = _http(f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/"
                                    + urllib.parse.quote(path)).decode("utf-8", "replace")
            except (urllib.error.URLError, TimeoutError, ValueError):
                notes.append(f"{path}: could not be downloaded; skipped")
        name, source = repo, f"https://github.com/{owner}/{repo}/tree/{ref}"
    else:
        root = Path(target).resolve()
        if not root.is_dir():
            raise ScanError(f"{target}: not a directory, and not a GitHub owner/repo@ref")
        files = _read_dir(root, other, notes)
        name, source = root.name, str(root)
    return _done(files, name, source, other, notes)


def _read_dir(root: Path, other: dict[str, str], notes: list[str]) -> dict[str, str]:
    files = {}
    for path in root.rglob("*"):
        rel = path.relative_to(root).as_posix()
        if path.is_dir() or rel.count("/") >= MAX_DEPTH or _skipped_dir(rel):
            continue
        if path.name in OTHER_ECOSYSTEMS:
            other.setdefault(OTHER_ECOSYSTEMS[path.name], rel)
            continue
        if not INTERESTING.search(rel) and not _optional_file(rel):
            continue
        try:
            files[rel] = path.read_text()
        except (UnicodeDecodeError, OSError):
            notes.append(f"{rel}: not readable as text; skipped")
    return files


def _done(files: dict[str, str], name: str, source: str, other: dict[str, str], notes: list[str]):
    for eco, path in sorted(other.items()):
        notes.append(f"{path}: {eco} is outside the catalog (Python and Node.js projects, their OS, runtimes and "
                     "databases); not read")
    return files, name, source, notes


# --------------------------------------------------------------------------
# parsing
# --------------------------------------------------------------------------

class Findings:
    def __init__(self) -> None:
        self.index = product_index()
        self.found: dict[str, tuple[str, str, str]] = {}  # product -> (cycle, provided_by, where)
        self.strong: set[str] = set()                     # products with an exact pin
        self.notes: list[str] = []
        self.unknown: set[str] = set()
        self.loose: dict[str, tuple[str, str]] = {}       # product -> (spec, where): a range, lowest version assumed
        self.newest: set[str] = set()  # of those, ranges with an upper bound: the newest line they allow, as pip installs
        self.lower: dict[str, str] = {}  # of the others, the range's lower bound (pytest>=3.7.1: 3.7.1)
        self.unpinned: dict[str, str] = {}                # product -> where: no version at all
        self.node_floor: tuple[str, str] | None = None    # (spec, where): engines' floor older than the graph covers
        self.locked: dict[str, tuple[str, str]] = {}      # name -> (version, lock file)
        self.locked_dev: set[str] = set()                 # names a lock file lists only for development
        self.lock_only: set[str] = set()                  # pins that come only from a lock file
        self.other_images: set[str] = set()
        self.unparsed: list[str] = []
        # every direct dependency a manifest declares, for coverage: (ecosystem, name) -> has a version or range
        self.declared: dict[tuple[str, str], bool] = {}
        # every PyPI requirement as written (name -> requirement text), for the resolver check of each plan step
        self.pins: dict[str, str] = {}
        # installed from source, not an index (name -> URL): a VCS or archive URL, kept as `name @ url`
        self.direct: dict[str, str] = {}
        # the project itself, or a directory in it (`-e .`, `-e ./backend`): (directory, file, dev-only)
        self.local: list[tuple[str, str, bool]] = []
        self.unnamed: list[str] = []  # source requirements with no name to give them (no #egg=)
        # what optional files and extras name, which the scan doesn't read as the app's: (file, extra or "", names;
        # None when setup.py builds them in code)
        self.optional: list[tuple[str, str, list[str] | None]] = []
        # setup.py files whose install_requires is built in code, with the .txt files that code names (a requirements
        # file the scan reads anyway covers it): (setup.py, names of .txt files in it)
        self.requires_in_code: list[tuple[str, list[str]]] = []
        # the same for extras built in code: setup.py -> the .txt files its code names (OpenSlides@3.1 reads
        # requirements/big_mode.txt into extras_require={"big_mode": ...}, a file its requirements.txt includes)
        self.extras_in_code: dict[str, list[str]] = {}
        # runtimes a Dockerfile built on an Ubuntu or Debian image installs with apt: product -> (version it names, or
        # None for the OS's default, where). They come from the OS release, whatever runtime.txt says (httpbin)
        self.apt: dict[str, tuple[str | None, str]] = {}
        self._noted: set = set()
        # where each requirement came from: True for development-only sources (requirements/local.txt, Poetry's dev
        # group, Pipfile [dev-packages]); a name only ever seen there is dev-only, set aside by the planner
        self.dev: bool | None = False
        self.devness: dict[str, list[bool]] = {}

    def _source(self, name: str) -> None:
        if self.dev is not None:
            self.devness.setdefault(name, []).append(self.dev)

    def declare(self, eco: str, name: str, versioned: bool) -> None:
        self.declared[(eco, name)] = self.declared.get((eco, name), False) or versioned

    def pin(self, name: str, spec: SpecifierSet, marker=None, extras=()) -> None:
        """Keep the strictest requirement seen for a PyPI package: an exact pin over a range over nothing."""
        self._source(name)
        if name in self.direct:  # pip installs it from that URL, whatever version another file names
            return
        rank = lambda sp: 2 if any(s.operator in ("==", "===") and "*" not in s.version for s in sp) else 1 if str(sp) else 0
        old = self.pins.get(name)
        if old is not None and rank(Requirement(old).specifier) >= rank(spec):
            return
        text = name + (f"[{','.join(sorted(extras))}]" if extras else "") + str(spec)
        self.pins[name] = text + (f"; {marker}" if marker is not None else "")

    def note_once(self, key, text: str) -> None:
        if key not in self._noted:
            self._noted.add(key)
            self.notes.append(text)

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
            if major_minor and any(k.startswith(m.group(1) + ".") for k in known):
                return major_minor  # PostgreSQL 9.5: before 10, its lines were 9.5 and 9.6, not 9
        if self.index[product]["cycle"] == "major" or major_minor is None:
            return m.group(1)
        return major_minor

    def add(self, product: str, version: str, where: str, provided_by: str = "self", strong: bool = True) -> None:
        product = ALIASES.get(product, product)
        if product not in self.index:
            self.unknown.add(product)
            return
        self._source(product)
        cycle = self.cycle_of(product, version)
        if not cycle:
            return
        if self.index[product]["ecosystem"] == "pypi":
            exact = re.match(r"^\d+(\.\d+)+", version.strip().lstrip("vV=^~<>! "))
            line = cycle
            cycle = resolve_cycle(product, exact.group(0) if exact else cycle)
            if exact and cycle != line and strong:  # a range's lower bound isn't a pin: its own note says what's assumed
                line = next((c.get("line", line) for c in _pypi_cycles(product) if c["cycle"] == cycle), line)
                where = f"{where}, pins {exact.group(0)}, inside the {cycle} part of the {line} line"
        if product in self.found and not strong and product in self.strong:
            return
        if product in self.found and not strong and product not in self.loose and product not in self.unpinned:
            return
        self.found[product] = (cycle, provided_by, where)
        self.unpinned.pop(product, None)
        if strong:
            self.strong.add(product)
            self.loose.pop(product, None)

    def spans_lines(self, product: str, spec: SpecifierSet, low: str) -> bool:
        """Does the range allow a release in a later line than its lower bound (requests>=2.20, pillow~=8.2)?"""
        try:
            v = Version(low)
        except InvalidVersion:
            return True
        nxt = f"{v.major + 1}" if self.index[product]["cycle"] == "major" else f"{v.major}.{v.minor + 1}"
        return spec.contains(nxt, prereleases=False)


def _norm(name: str) -> str:
    name = name.lower().replace("_", "-").replace(".", "-")
    return ALIASES.get(name, name)


def _from_specifier(f: Findings, name: str, spec: SpecifierSet, where: str, marker=None, extras=()) -> None:
    """Record a PyPI product from a version specifier: an exact pin, a pinned line, a range, or nothing."""
    f.declare("pypi", name, bool(str(spec)))
    f.pin(name, spec, marker, extras)
    if name not in f.index or f.index[name]["ecosystem"] != "pypi":
        f.unknown.add(name)
        return
    exact = [s.version for s in spec if s.operator in ("==", "===") and "*" not in s.version]
    if exact:
        f.add(name, exact[0], where)
        return
    wild = [s.version.removesuffix(".*") for s in spec if s.operator == "==" and s.version.endswith(".*")]
    lows = wild or [s.version for s in spec if s.operator in ("~=", ">=", ">")]
    if not lows:
        if name not in f.found:
            f.unpinned.setdefault(name, where)
        return
    if name in f.strong:
        return
    # a range that spans release lines: with an upper bound, pip installs the newest release it allows
    # (OpenSlides@3.1's Django>=2.1,<2.3 is 2.2, not 2.1, which made a pointless 2.1 -> 2.2 step); with none (>=2.20),
    # the lowest, since the newest is today's release, which the code may never have run with
    spans = not wild and f.spans_lines(name, spec, lows[0])
    top = _newest_allowed(name, spec) if spans and any(s.operator in ("<", "<=", "~=") for s in spec) else None
    f.add(name, top or _release(name, lows[0]), where, strong=False)
    if spans:
        f.loose[name] = (str(spec), where)
        (f.newest.add if top else f.newest.discard)(name)
        f.lower[name] = lows[0]


def _lower_bound_text(product: str, cycle: str, low: str) -> str:
    """What a range with no upper bound is read as, and why: the graph's node for its lower bound, not the newest
    release it allows (today's, which the code may never have run with). A node that is part of a release line is
    named by its last patch (pytest>=3.7.1 is read as the "3.10.1" node, 3.3.0 to 3.10.1), so the lower bound is
    named beside it: "assumed 3.10.1, the oldest it allows" read as a version the range doesn't start at."""
    part = next((c for c in _pypi_cycles(product) if c["cycle"] == cycle), None)
    if part and part.get("line", cycle) != cycle:
        said = (f": its lower bound, {low}, is in the graph's {cycle} node, releases {part.get('first', low)} to "
                f"{part['latest']}, whose requirements are read from {part['latest']}")
    else:
        said = f", the release line of its lower bound, {low}" if low != cycle else ", its lower bound"
    return f"{said}. Not the newest it allows: that is today's release, which the code may never have run with "


def _release(product: str, v: str) -> str:
    """A lower bound as the release it starts at: >=1.3 allows 1.3.0 first, and a bare "1.3" would be read as the
    line's newest part (SQLAlchemy's 1.3.24 node, 1.3.16 to 1.3.24), which the range doesn't start at. Kept as
    written where the padded release is in no node the graph has (a line it covers from a later patch)."""
    padded = v + ".0" * (2 - v.count(".")) if re.fullmatch(r"\d+(\.\d+)?", v) else v
    return padded if padded != v and resolve_cycle(product, padded) in known_cycles(product) else v


def _newest_allowed(name: str, spec: SpecifierSet) -> str | None:
    """The newest release the graph knows that a range allows: a release line's latest or first version."""
    from .stack import _pypi_cycles
    best = None
    for c in _pypi_cycles(name):
        for v in (c.get("latest"), c.get("first")):
            try:
                if v and spec.contains(v, prereleases=False) and (best is None or Version(v) > Version(best)):
                    best = v
            except InvalidVersion:
                continue
    return best


def _python_req(f: Findings, req_text: str, where: str) -> None:
    try:
        req = Requirement(req_text)
    except InvalidRequirement:
        f.unparsed.append(where)
        return
    if req.url:
        _keep_direct(f, _norm(req.name), req.url, req.extras, req.marker)
        return
    _from_specifier(f, _norm(req.name), req.specifier, where, req.marker, req.extras)


SOURCE_URL = ("git+", "hg+", "svn+", "bzr+", "http://", "https://", "file:")


def _keep_direct(f: Findings, name: str, url: str, extras=(), marker=None) -> None:
    f._source(name)
    f.declare("pypi", name, True)
    f.direct[name] = url
    f.pins[name] = (name + (f"[{','.join(sorted(extras))}]" if extras else "") + f" @ {url}"
                    + (f"; {marker}" if marker is not None else ""))


def _https(f: Findings, url: str, path: str) -> str:
    """git:// on GitHub as git+https://: GitHub stopped serving the unauthenticated git protocol in 2022, so
    centerofci/mathesar's git+git://github.com/centerofci/sqlalchemy-filters can't be fetched as written (verify failed
    every step on it). The same repository over https; the scan says so."""
    m = re.match(r"^(?:git\+)?git://github\.com/(.+)$", url)
    if not m:
        return url
    new = "git+https://github.com/" + m.group(1)
    f.notes.append(f"{path}: {url.split('@')[0].split('#')[0]} is read as {new.split('@')[0].split('#')[0]} (GitHub no "
                   "longer serves the git:// protocol; the same repository over https)")
    return new


def _direct(f: Findings, line: str, path: str) -> bool:
    """A requirement pip installs from source, not an index: the project itself (`-e .`), a directory in it, or a VCS
    or archive URL (git+https://github.com/justanr/flask-allows.git@<branch>#egg=flask-allows). Kept as a PEP 508
    direct reference (`name @ url`), so the resolver and verify install it as pip would: flaskbb/flaskbb's plugins
    require FlaskBB, which only its `-e .` provides. Returns whether the line was one (kept, or noted and skipped)."""
    m = re.match(r"^(?:-e|--editable)(?:\s+|=)(.+)$", line)
    target = (m.group(1) if m else line).strip()
    named = re.match(r"^([A-Za-z0-9][\w.\-]*)\s*(?:\[([^\]]*)\])?\s*@\s*(\S+)", target)
    if named and not target.startswith(SOURCE_URL):
        url = named.group(3)
        if url.startswith((".", "/")) or url.startswith("file:") and not url.startswith("file:///"):
            f.local.append((os.path.normpath(url.removeprefix("file:")), path, bool(f.dev)))
            return True
        extras = [e.strip() for e in (named.group(2) or "").split(",") if e.strip()]
        _keep_direct(f, _norm(named.group(1)), _https(f, url, path), extras)
        return True
    if target.startswith(SOURCE_URL) or target.startswith("git://"):
        egg = re.search(r"[#&]egg=([A-Za-z0-9][\w.\-]*)", target)
        url = _https(f, re.sub(r"egg=[^&]*&?", "", target).rstrip("#&"), path)
        if egg:
            _keep_direct(f, _norm(egg.group(1)), url)
        else:
            f.unnamed.append(target)
        return True
    if target == "." or target.startswith(("./", "../")) or (m and not target.startswith("-")):
        sub = os.path.normpath(target)
        if sub.startswith(".."):
            f.unnamed.append(target)  # outside the repository
        else:
            f.local.append((sub, path, bool(f.dev)))
        return True
    return False


def _project_name(files: dict[str, str], sub: str) -> str | None:
    """The name a directory of the project installs as: pyproject.toml's, setup.cfg's or setup.py's."""
    base = "" if sub in (".", "") else sub.strip("/") + "/"
    text = files.get(base + "pyproject.toml")
    if text:
        try:
            doc = tomllib.loads(text)
            name = (doc.get("project") or {}).get("name") or ((doc.get("tool") or {}).get("poetry") or {}).get("name")
            if name:
                return name
        except tomllib.TOMLDecodeError:
            pass
    text = files.get(base + "setup.cfg")
    if text:
        cp = ConfigParser()
        try:
            cp.read_string(text)
            if cp.has_option("metadata", "name"):
                return cp.get("metadata", "name").strip()
        except ConfigError:
            pass
    text = files.get(base + "setup.py")
    m = re.search(r"\bname\s*=\s*['\"]([A-Za-z0-9][\w.\-]*)['\"]", text or "")
    return m.group(1) if m else None


def _logical_lines(text: str) -> list[str]:
    """Lines with backslash continuations joined (pip-compile --generate-hashes, multi-line RUN)."""
    return re.sub(r"\\\s*\n", " ", text).splitlines()


DEV_NAMES = {"dev", "devel", "develop", "development", "local", "test", "tests", "testing", "ci", "lint", "linting",
             "docs", "doc", "qa", "style", "typing", "debug"}


# Development tools by name: linters, formatters, test runners, type checkers, debuggers. Set aside even when a repo pins
# them in requirements.txt (justdjango/django-react-ecommerce pins pylint 2.3.1 and isort 4.3.21 there): production
# deploys don't run them, and their own pins (pylint's isort<5) shouldn't steer an upgrade plan.
DEV_TOOLS = {"pylint", "pylint-django", "pylint-plugin-utils", "pylint-celery", "pylint-flask", "astroid", "isort", "black",
             "flake8", "pyflakes", "pycodestyle", "pep8", "mccabe", "autopep8", "yapf", "ruff", "pytest", "coverage",
             "codecov", "mypy", "mypy-extensions", "pre-commit", "tox", "nox", "bandit", "ipython", "ipdb", "pdbpp",
             "pytest-django", "pytest-cov", "pytest-mock", "pytest-flask", "pytest-xdist", "factory-boy", "freezegun",
             "responses", "nose", "mock", "twine", "sphinx", "django-debug-toolbar", "django-stubs", "watchdog-dev",
             # npm's: linters, formatters, test runners and dev servers (SamR1/FitTrackee's plan made Prettier 1 -> 2 its
             # first deploy); build tools a deploy runs (webpack, babel, sass, typescript) stay planned
             "eslint", "babel-eslint", "prettier", "jest", "mocha", "chai", "supertest", "nodemon", "webpack-dev-server",
             "tslint", "husky", "lint-staged", "cypress", "sinon", "nyc", "karma"}


INSTALLER_TOOLS = {"pip", "setuptools", "wheel", "distribute", "pip-tools"}


def dev_tool(name: str) -> bool:
    return name in DEV_TOOLS or name.startswith(("flake8-", "pytest-", "types-", "sphinx-", "mypy-", "eslint-",
                                                 "@typescript-eslint/", "@testing-library/", "jest-", "stylelint",
                                                 "karma-", "@commitlint/"))


# The module a development tool imports as, where it isn't its name with "-" as "_"
TOOL_MODULES = {"django-debug-toolbar": "debug_toolbar", "factory-boy": "factory", "ipython": "IPython",
                "pytest-xdist": "xdist"}


def _dev_code(rel: str) -> bool:
    """A file of the project's that runs only in development: tests, development settings (settings/local.py,
    settings_dev.py), task runners."""
    parts = rel.lower().split("/")
    stem = parts[-1].removesuffix(".py")
    toks = [t for x in parts[:-1] + [stem] for t in re.split(r"[-_.]", x) if t]
    return stem.startswith("test") or stem.endswith("_test") or stem in ("conftest", "setup", "noxfile", "fabfile",
                                                                          "tasks", "tox") \
        or any(t in DEV_NAMES for t in toks)


def _code_files(source: str | None):
    """The project's own Python files outside tests and development settings, as (path, text): read from the
    scanned directory, or from a copy of a GitHub repository's code (fetched once per run; verify reuses it)."""
    if source and Path(source).is_dir():
        base = Path(source)
    else:
        from .project import root, use
        use(source)
        got = root()
        if isinstance(got, str):
            return
        base = got
    for path in sorted(base.rglob("*.py")):
        rel = path.relative_to(base).as_posix()
        if rel.count("/") >= MAX_DEPTH or _skipped_dir(rel) or _dev_code(rel):
            continue
        try:
            yield rel, path.read_text(errors="replace")
        except OSError:
            continue


# Settings a plan reads (with the step they matter at): CRISPY_TEMPLATE_PACK, since django-crispy-forms 2.0 moved its
# Bootstrap template packs into packages of their own (api.also_lines)
READ_SETTINGS = {"django-crispy-forms": "CRISPY_TEMPLATE_PACK"}


def settings_read(source: str | None, names: set[str]) -> list[str]:
    """["CRISPY_TEMPLATE_PACK=bootstrap4"]: the settings READ_SETTINGS names for the packages in `names`, as the
    project's settings modules (not development ones) set them."""
    want = {v for k, v in READ_SETTINGS.items() if k in names}
    out = {}
    for rel, text in (_code_files(source) if want else []):
        if "settings" not in rel.lower():
            continue
        for key in sorted(want - set(out)):
            m = re.search(rf"""^{key}\s*=\s*['"]([\w.-]+)['"]""", text, re.M)
            if m:
                out[key] = m.group(1)
    return [f"{k}={v}" for k, v in sorted(out.items())]


def app_uses(source: str | None, names: list[str]) -> dict[str, str]:
    """Development tools by name that the project's own code loads outside development: imported by a module that
    isn't a test or development settings, or named in a settings module (INSTALLED_APPS, MIDDLEWARE). vitorfs/colossus
    pins django-debug-toolbar 1.11 in requirements/base.txt and its settings.py loads it in INSTALLED_APPS and
    MIDDLEWARE: set aside, nothing moved it, and Django 3.0 then broke it (django.utils.six). {name: the first file}."""
    if not names:
        return {}
    mods = {n: TOOL_MODULES.get(n, n.replace("-", "_")) for n in names}
    found: dict[str, str] = {}
    for rel, text in _code_files(source):
        settings = "settings" in rel.lower()
        for n, mod in mods.items():
            if n in found:
                continue
            if re.search(rf"^\s*(?:from|import)\s+{re.escape(mod)}\b", text, re.M) or \
                    settings and re.search(rf"""['"]{re.escape(mod)}(?:\.[\w.]+)?['"]""", text):
                found[n] = rel
    return found


def dev_file(path: str) -> bool:
    """requirements/local.txt, requirements-dev.txt, dev-requirements.txt, requirements/test.txt: development only."""
    parts = path.lower().rsplit("/", 2)
    base = parts[-1].removesuffix(".txt")
    if len(parts) > 1 and parts[-2] == "requirements":
        name = base
    elif base.startswith("requirements"):
        name = base[len("requirements"):]
    elif base.endswith("requirements"):
        name = base[:-len("requirements")]
    else:
        return False
    return any(tok in DEV_NAMES for tok in re.split(r"[-_.]", name) if tok)


def _optional_file(path: str) -> bool:
    """optional-requirements.txt, extra-requirements.txt: a requirement file the scan doesn't read as the app's own.
    Development files (dev-requirements.txt) are left out: plans set those aside anyway."""
    return bool(OPTIONAL_FILE.search(path)) and not INTERESTING.search(path) and not dev_file(path)


def _req_names(lines) -> list[str]:
    """The package names requirement lines give, as written (for the note on optional dependencies)."""
    out = []
    for line in lines:
        line = re.split(r"\s#|^#", str(line), maxsplit=1)[0].strip()
        line = re.split(r"\s+--?[a-z]", line, maxsplit=1)[0].strip()
        if not line or line.startswith(("-", "git+", "http://", "https://", ".", "/")):  # not httplib2
            continue
        try:
            out.append(Requirement(line).name)
        except InvalidRequirement:
            continue
    return out


def _optional(f: Findings, path: str, extra: str, names: list[str] | None) -> None:
    if extra.lower() not in DEV_NAMES:  # [test], [docs], [dev]: development extras, not what the app runs with
        f.optional.append((path, extra, names))


def _setup_strings(node, assigned: dict, depth: int = 0) -> tuple[list[str], bool]:
    """The strings a setup() argument lists, and whether that is all of it: a list or tuple of string literals, a name
    assigned one, or a sum of those (`base + ["gunicorn"]`). Anything else is built in code."""
    if depth > 4:
        return [], False
    if isinstance(node, ast.Name) and node.id in assigned:
        return _setup_strings(assigned[node.id], assigned, depth + 1)
    if isinstance(node, (ast.List, ast.Tuple)):
        out = [e.value for e in node.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
        return out, len(out) == len(node.elts)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        a, ok_a = _setup_strings(node.left, assigned, depth + 1)
        b, ok_b = _setup_strings(node.right, assigned, depth + 1)
        return a + b, ok_a and ok_b
    return [], False


def parse_setup_py(f: Findings, path: str, text: str) -> None:
    """setup.py's install_requires, read as setup.cfg's is (pretalx/pretalx v1.0.0 lists its 31 packages there and
    nowhere else), and its extras_require, for the note on what the scan doesn't read. Read as code, never run: an
    install_requires built in code is named on check's "Not read:" line, unless that code reads a requirements file
    the scan reads too."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        f.notes.append(f"{path}: not valid Python; its install_requires and extras weren't read")
        return
    assigned = {t.id: n.value for n in ast.walk(tree) if isinstance(n, ast.Assign) for t in n.targets
                if isinstance(t, ast.Name)}
    for node in ast.walk(tree):
        for kw in getattr(node, "keywords", None) or []:
            if kw.arg == "install_requires":
                items, whole = _setup_strings(kw.value, assigned)
                for item in items:
                    _python_req(f, item, path)
                if not whole:
                    txt = sorted({c.value for c in ast.walk(tree) if isinstance(c, ast.Constant)
                                  and isinstance(c.value, str) and c.value.strip().endswith(".txt")})
                    f.requires_in_code.append((path, txt))
                continue
            if kw.arg != "extras_require":
                continue
            txt = sorted({c.value.strip() for c in ast.walk(tree) if isinstance(c, ast.Constant)
                          and isinstance(c.value, str) and c.value.strip().endswith(".txt")})
            value = assigned.get(kw.value.id) if isinstance(kw.value, ast.Name) else kw.value
            if not isinstance(value, ast.Dict):
                _optional(f, path, "extras_require", None)  # built in code: say it's there
                f.extras_in_code[path] = txt
                continue
            for k, v in zip(value.keys, value.values):
                if isinstance(k, ast.Constant) and isinstance(k.value, str):
                    items = v.elts if isinstance(v, (ast.List, ast.Tuple, ast.Set)) else []
                    names = [e.value for e in items if isinstance(e, ast.Constant) and isinstance(e.value, str)]
                    listed = len(names) == len(items) and items
                    _optional(f, path, k.value, _req_names(names) if listed else None)
                    if not listed:
                        f.extras_in_code[path] = txt


def parse_requirements(f: Findings, path: str, text: str) -> None:
    f.dev = dev_file(path)
    for line in _logical_lines(text):
        line = re.split(r"\s#|^#", line, maxsplit=1)[0].strip()
        line = re.split(r"\s+--?[a-z]", line, maxsplit=1)[0].strip()  # --hash=..., --install-option
        # a URL with no name: skipped (not httpx or httplib2, which are package names)
        if not line or _direct(f, line, path) or line.startswith(("-", "git+", "http://", "https://", ".", "/")):
            continue
        _python_req(f, line, path)
    f.dev = False


def _poetry_spec(spec: str) -> SpecifierSet | None:
    """Poetry constraint (^1.2, ~1.2, 1.2.3, >=1,<2, *) as a PEP 440 specifier set."""
    out = []
    for part in [p.strip() for p in spec.split(",") if p.strip()]:
        if part == "*":
            continue
        m = re.match(r"^(\^|~(?!=))\s*(\d+(?:\.\d+)*)", part)
        if m:
            nums = [int(x) for x in m.group(2).split(".")]
            if m.group(1) == "^":
                i = next((k for k, n in enumerate(nums) if n), len(nums) - 1)
            else:
                i = 1 if len(nums) > 1 else 0
            upper = nums[: i + 1]
            upper[i] += 1
            out += [f">={m.group(2)}", "<" + ".".join(map(str, upper))]
        elif re.match(r"^\d", part):
            out.append("==" + part)
        else:
            out.append(part)
    try:
        return SpecifierSet(",".join(out))
    except InvalidSpecifier:
        return None


def parse_pyproject(f: Findings, path: str, text: str) -> None:
    try:
        doc = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        f.notes.append(f"{path}: not valid TOML ({exc}); skipped")
        return
    proj = doc.get("project", {})
    for dep in proj.get("dependencies", []):
        _python_req(f, dep, path)
    for extra, deps in (proj.get("optional-dependencies") or {}).items():
        if isinstance(deps, list):
            _optional(f, path, extra, _req_names(deps))
    rp = proj.get("requires-python")
    poetry = doc.get("tool", {}).get("poetry", {})
    groups = [(poetry.get("dependencies", {}), False), (poetry.get("dev-dependencies", {}), True)]
    groups += [(g.get("dependencies", {}), gname.lower() in DEV_NAMES)
               for gname, g in (poetry.get("group") or {}).items() if isinstance(g, dict)]
    for deps, dev in groups:
        f.dev = dev
        for name, spec in deps.items():
            if name.lower() == "python":
                rp = rp or (spec if isinstance(spec, str) else None)
                continue
            if isinstance(spec, list):  # multiple constraints: take the first
                spec = spec[0] if spec else ""
            if isinstance(spec, dict):
                if "version" not in spec:  # git, path or url dependency
                    continue
                spec = spec["version"]
            ss = _poetry_spec(spec) if isinstance(spec, str) else None
            if ss is None:
                f.unparsed.append(path)
                continue
            _from_specifier(f, _norm(name), ss, path)
    f.dev = False
    if rp:
        m = re.search(r"3\.\d+", rp)
        if m:
            f.add("python", m.group(0), path + " (requires-python)", strong=False)


def parse_setup_cfg(f: Findings, path: str, text: str) -> None:
    cp = ConfigParser()
    try:
        cp.read_string(text)
    except ConfigError:
        f.notes.append(f"{path}: not a valid setup.cfg; skipped")
        return
    for line in cp.get("options", "install_requires", fallback="").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            _python_req(f, line, path)
    if cp.has_section("options.extras_require"):
        for extra in cp.options("options.extras_require"):
            if extra not in cp.defaults():
                _optional(f, path, extra, _req_names(cp.get("options.extras_require", extra, raw=True).splitlines()))


def parse_pipfile(f: Findings, path: str, text: str) -> None:
    try:
        doc = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        f.notes.append(f"{path}: not valid TOML ({exc}); skipped")
        return
    for section in ("packages", "dev-packages"):
        f.dev = section == "dev-packages"
        for name, spec in (doc.get(section) or {}).items():
            if isinstance(spec, dict):
                if "version" not in spec:
                    continue
                spec = spec["version"]
            if not isinstance(spec, str):
                continue
            try:
                ss = SpecifierSet("" if spec.strip() == "*" else spec)
            except InvalidSpecifier:
                f.unparsed.append(path)
                continue
            _from_specifier(f, _norm(name), ss, path)
    f.dev = False
    pv = (doc.get("requires") or {}).get("python_version")
    if pv:
        f.add("python", str(pv), path)


def js_lock_versions(base: str, text: str, names: set[str]) -> dict[str, set[str]]:
    """Every version of these npm packages a package-lock.json or yarn.lock installs, nested copies too (webpack 4.41.3
    under @vue/cli-service 4)."""
    out: dict[str, set[str]] = {}
    try:
        if base == "package-lock.json":
            doc = json.loads(text)
            for key, rec in (doc.get("packages") or {}).items():  # lockfileVersion 2 and 3
                name = key.rsplit("node_modules/", 1)[-1]
                if "node_modules/" in key and name in names and isinstance(rec, dict) and rec.get("version"):
                    out.setdefault(name, set()).add(rec["version"])
            todo = [doc.get("dependencies") or {}]  # lockfileVersion 1: nested "dependencies"
            while todo:
                for name, rec in todo.pop().items():
                    if isinstance(rec, dict):
                        if name in names and rec.get("version"):
                            out.setdefault(name, set()).add(rec["version"])
                        todo.append(rec.get("dependencies") or {})
        elif base == "yarn.lock":
            for m in re.finditer(r'^"?(@?[^@\s"]+)@[^\n]*:\n(?:\s+[^\n]*\n)*?\s+version:? "?([^"\s]+)"?', text, re.M):
                if m.group(1) in names:
                    out.setdefault(m.group(1), set()).add(m.group(2))
    except (json.JSONDecodeError, AttributeError):
        return {}
    return out


def parse_lock(f: Findings, path: str, text: str) -> None:
    """Exact versions from a lock file. Used only for packages a manifest names without an exact pin."""
    base = path.rsplit("/", 1)[-1]
    found: dict[str, str] = {}
    dev: set[str] = set()
    try:
        if base == "poetry.lock":
            for pkg in tomllib.loads(text).get("package", []):
                found[_norm(pkg["name"])] = pkg["version"]
                if pkg.get("category") == "dev":  # Poetry before 1.2 marks development-only packages
                    dev.add(_norm(pkg["name"]))
        elif base == "Pipfile.lock":
            doc = json.loads(text)
            for section in ("default", "develop"):
                for name, rec in (doc.get(section) or {}).items():
                    v = str(rec.get("version", "")).lstrip("=")
                    if v:
                        if section == "develop" and _norm(name) not in found:
                            dev.add(_norm(name))
                        elif section == "default":
                            dev.discard(_norm(name))
                        found.setdefault(_norm(name), v)
        elif base == "package-lock.json":
            doc = json.loads(text)
            for key, rec in (doc.get("packages") or {}).items():
                if key.count("node_modules/") == 1 and rec.get("version"):
                    found[key.removeprefix("node_modules/")] = rec["version"]
            for name, rec in (doc.get("dependencies") or {}).items():
                if isinstance(rec, dict) and rec.get("version"):
                    found.setdefault(name, rec["version"])
        elif base == "yarn.lock":
            for m in re.finditer(r'^"?(@?[^@\s"]+)@[^\n]*:\n(?:\s+[^\n]*\n)*?\s+version:? "?([^"\s]+)"?', text, re.M):
                found.setdefault(m.group(1), m.group(2))
    except (tomllib.TOMLDecodeError, json.JSONDecodeError, KeyError, AttributeError) as exc:
        f.notes.append(f"{path}: could not read this lock file ({type(exc).__name__}); skipped")
        return
    for name, version in found.items():
        f.locked.setdefault(name, (version, path))
    f.locked_dev |= dev


def _image(f: Findings, image: str, where: str) -> None:
    image = image.strip().strip('"\'')
    if not image or image.lower() == "scratch":
        return
    repo_part, _, tag = image.removeprefix("docker.io/").removeprefix("library/").partition(":")
    tag = tag.split("@")[0]
    if repo_part in VENDOR_IMAGES and re.match(r"^\d", tag):
        f.add(VENDOR_IMAGES[repo_part], tag, f"{where} (image {image})", provided_by="self")
        return
    if "/" in repo_part:
        # not an official image; some name the runtime in the tag (tiangolo/uvicorn-gunicorn-fastapi:python3.8)
        m = re.search(r"python-?(3\.\d+)", tag)
        if m:
            f.add("python", m.group(1), f"{where} (image {image}, its tag names Python {m.group(1)})", strong=False)
        else:
            f.other_images.add(image)
        return
    name = repo_part
    if name in IMAGES:
        product = IMAGES[name]
        version = NODE_CODENAMES.get(tag.split("-")[0], tag) if product == "nodejs" else tag
        if not re.match(r"^\d", version):
            # Python isn't left unchecked for it: the scan assumes one from the pins, and its note says which
            f.note_once(("img", image), f"{where}: image {image} names no {f.index[product]['title']} version; "
                        + ("set it with --set python=<version> or in lockstep.yml" if product == "python" else
                           "not checked (set it in lockstep.yml)"))
            return
        if product == "python" and re.fullmatch(r"\d+", version.split("-")[0]):
            # python:3, python:3-buster: a floating tag, whatever 3.x was newest when the image was built
            # (centerofci/mathesar read "Python 3, older than the graph", and no Python step was planned)
            f.note_once(("img", image), f"{where}: image {image} names Python {version.split('-')[0]} with no minor "
                        "version, a floating tag (the newest one when the image was built), so it is taken as no Python "
                        "version named; set it with --set python=<version>")
        else:
            f.add(product, version, f"{where} (image {image})", provided_by="self")
        if product in ("python", "nodejs"):
            if "alpine" in tag:
                f.note_once(("img", image), f"{where}: image {image} is Alpine Linux, which is outside the catalog "
                            "(Ubuntu and Debian); the OS is not checked")
            elif not any(code in tag for code in DEBIAN_CODENAMES):
                f.note_once(("img", image), f"{where}: image {image} doesn't name its Debian release (it changes as "
                            "the image is rebuilt), so the OS is not checked; a tag like …-bookworm pins it")
        for code, number in DEBIAN_CODENAMES.items():
            if code in tag:
                f.add("debian", number, f"{where} (image {image})", provided_by="os")
    elif name == "ubuntu":
        f.add("ubuntu", UBUNTU_CODENAMES.get(tag, tag), f"{where} (image {image})", provided_by="os")
    elif name == "debian":
        number = DEBIAN_CODENAMES.get(tag.split("-")[0], tag)
        f.add("debian", number, f"{where} (image {image})", provided_by="os")
    else:
        f.other_images.add(image)


class _TextLoader(yaml.SafeLoader):
    """YAML with every scalar kept as written: a build arg of 3.10 is "3.10", not 3.1 (anchors and << merges work)."""


_TextLoader.yaml_implicit_resolvers = {
    k: [(tag, rx) for tag, rx in v if tag not in ("tag:yaml.org,2002:float", "tag:yaml.org,2002:int")]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}


def compose_build_args(files: dict[str, str]) -> dict[str, tuple[str, str]]:
    """The build args compose files pass to a Dockerfile: {name: (value, file)}. jamescurtin/demo-cookiecutter-flask's
    Dockerfile reads FROM python:${INSTALL_PYTHON_VERSION}-slim-buster with no usable default, and its
    docker-compose.yml gives INSTALL_PYTHON_VERSION: 3.8 (through a YAML anchor)."""
    out: dict[str, tuple[str, str]] = {}
    for path in sorted(files, key=lambda p: (p.count("/"), p)):
        if not re.match(r"(docker-)?compose.*\.ya?ml$", path.rsplit("/", 1)[-1]):
            continue
        try:
            doc = yaml.load(files[path], Loader=_TextLoader) or {}
        except yaml.YAMLError:
            continue
        services = doc.get("services") if isinstance(doc, dict) else None
        for svc in services.values() if isinstance(services, dict) else []:
            build = svc.get("build") if isinstance(svc, dict) else None
            args = build.get("args") if isinstance(build, dict) else None
            pairs = args.items() if isinstance(args, dict) else (
                (x.split("=", 1) + [""])[:2] for x in args if isinstance(x, str)) if isinstance(args, list) else []
            for k, v in pairs:
                v = _substitute(str(v or ""), {})
                if isinstance(k, str) and v and "$" not in v:
                    out.setdefault(k, (v, path))
    return out


def _substitute(text: str, args: dict[str, str]) -> str:
    """$NAME, ${NAME} and ${NAME:-default} (or ${NAME-default}) with the build args known; others left as they are."""
    def one(m: re.Match) -> str:
        name = m.group(1) or m.group(3)
        if name in args:
            return args[name]
        return m.group(2) if m.group(2) is not None else m.group(0)
    return re.sub(r"\$\{(\w+)(?::?-([^}]*))?\}|\$(\w+)", one, text)


def parse_dockerfile(f: Findings, path: str, text: str, given: dict[str, tuple[str, str]] | None = None) -> None:
    """given: build args from compose files ({name: (value, file)}), which override an ARG's default, as
    docker compose build does."""
    args: dict[str, str] = {}
    passed: dict[str, str] = {}  # the build args compose gave, by name: said where the version came from
    stages: set[str] = set()
    os_image = False
    lines = _logical_lines(text)
    for line in lines:
        m = re.match(r"^\s*ARG\s+(\w+)(?:=(\S+))?", line, re.I)
        if m:
            if given and m.group(1) in given:
                args[m.group(1)], passed[m.group(1)] = given[m.group(1)][0], given[m.group(1)][1]
            elif m.group(2):
                value = _substitute(m.group(2).strip('"\''), args)
                if "$" not in value and re.search(r"\d", value):  # not ${X:-PYTHON_VERSION_NOT_SET}
                    args[m.group(1)] = value
        m = re.match(r"^\s*FROM\s+(?:--platform=\S+\s+)?(\S+)(?:\s+AS\s+(\S+))?", line, re.I)
        if m:
            image = _substitute(m.group(1), args)
            if m.group(2):
                stages.add(m.group(2).lower())
            if image.lower() in stages:
                continue  # an earlier build stage, not an image
            if "$" in image:
                f.notes.append(f"{path}: FROM {m.group(1)} depends on a build argument with no default; skipped")
            else:
                used = [f"{k}: {args[k]} from {passed[k]}" for k in passed if re.search(rf"\$\{{?{k}\b", m.group(1))]
                _image(f, image, path + (f" (build arg {', '.join(used)})" if used else ""))
                base = image.removeprefix("docker.io/").removeprefix("library/").split(":")[0].lower()
                os_image = base in ("ubuntu", "debian")  # the last FROM is the image the app runs in
    # a Python the Dockerfile installs itself runs the app, not the OS's from apt beside it (simple-login/app: `uv python
    # install` of its .python-version's 3.12.8 on ubuntu:22.04, with apt's python3-dev for builds; the scan took
    # Ubuntu's 3.10 and planned a move to 3.12). Its version: the install line's, else .python-version's
    own = next((m for line in lines for m in [re.search(r"\b(uv\s+python\s+install|pyenv\s+install)\b([^&;|]*)", line)]
                if m), None)
    if own:
        how = " ".join(own.group(1).split())
        v = re.search(r"(?<![\w.$])3\.\d+(?:\.\d+)*(?![\w.])", own.group(2))
        if v:
            f.add("python", v.group(0), f"{path} ({how} {v.group(0)})")
    for line in lines:
        m = re.search(r"\bapt(?:-get)?\s+install\b(.*)", line)
        if m:
            for pkg in re.findall(r"(?<![\w.-])([a-z0-9][a-z0-9.+-]*)", m.group(1).split("&&")[0]):
                pv = re.fullmatch(r"python(3\.\d+)", pkg)
                dbv = re.fullmatch(r"(postgresql|mariadb-server|mysql-server)-(\d+(?:\.\d+)?)", pkg)
                if own and (pv or APT.get(pkg) == "python"):
                    if os_image and not any(n.startswith(f"{path}: {how} installs") for n in f.notes):
                        f.notes.append(f"{path}: {how} installs the Python the app runs on; apt's {pkg} beside it is "
                                       "the OS's, so Python doesn't move with the OS")
                    continue
                if os_image and (pv or APT.get(pkg) == "python") and "python" not in f.apt:
                    f.apt["python"] = (pv.group(1) if pv else None, f"{path} (apt install {pkg})")
                if pv and "python" not in f.found:
                    f.add("python", pv.group(1), f"{path} (apt install {pkg})", provided_by="os")
                elif dbv and APT[dbv.group(1)] not in f.found:
                    f.add(APT[dbv.group(1)], dbv.group(2), f"{path} (apt install {pkg})", provided_by="os")
                elif pkg in APT and APT[pkg] not in f.found:
                    f.found[APT[pkg]] = ("?", "os", f"{path} (apt install {pkg})")
        m = re.search(r"\bpip3?\s+install\b(.*)", line)
        if m:
            for tok in m.group(1).split("&&")[0].split():
                tok = tok.strip("'\"")
                if "==" in tok and not tok.startswith("-"):
                    _python_req(f, tok, f"{path} (pip install)")


def parse_compose(f: Findings, path: str, text: str) -> None:
    try:
        doc = yaml.safe_load(text) or {}
    except yaml.YAMLError:
        f.notes.append(f"{path}: not valid YAML (often a template); skipped")
        return
    services = doc.get("services") if isinstance(doc, dict) else None
    for svc in (services or {}).values() if isinstance(services, dict) else []:
        if isinstance(svc, dict) and isinstance(svc.get("image"), str):
            if "$" in svc["image"]:
                continue
            _image(f, svc["image"], path)


def parse_package_json(f: Findings, path: str, text: str) -> None:
    try:
        doc = json.loads(text)
    except json.JSONDecodeError:
        f.notes.append(f"{path}: not valid JSON; skipped")
        return
    if not isinstance(doc, dict):
        return
    for section in ("dependencies", "devDependencies"):
        for name, spec in (doc.get(section) or {}).items():
            f.declare("npm", name, isinstance(spec, str) and bool(re.search(r"\d", spec)) and not spec.startswith(("http", "git", "file:")))
            if name not in f.index:
                f.unknown.add(name)
            elif f.index[name]["ecosystem"] == "npm" and isinstance(spec, str):
                m = re.search(r"\d+(\.\d+)*", spec)
                if not m or spec.strip() in ("*", "latest", "x") or spec.startswith(("http", "git", "file:")):
                    f.unpinned.setdefault(name, path)
                    continue
                f.add(name, m.group(0), path, strong=not spec.strip().startswith(">"))
                if spec.strip().startswith(">") and "<" not in spec:
                    f.loose[name] = (spec, path)
    node = (doc.get("engines") or {}).get("node") if isinstance(doc.get("engines"), dict) else None
    if isinstance(node, str):
        m = re.search(r"\d+", node)
        if m:
            # a floor (">=4") says which Node.js the code allows, not which one runs it: one older than the graph covers
            # isn't taken as the version in use (hjlarry/flask-shop's ">=4" got a Node.js 4 -> 8 deploy, while the scan
            # also said no Node.js version was found); one the graph covers is assumed, and the scan says so
            floor = node.strip().startswith(">") and "<" not in node and "||" not in node
            known = known_cycles("nodejs")
            if floor and known and int(m.group(0)) < min(int(c) for c in known if c.isdigit()):
                f.node_floor = (node.strip(), path)
            else:
                f.add("nodejs", m.group(0), path + " (engines)", strong=False)
                if floor and (f.found.get("nodejs") or ("", "", ""))[2] == path + " (engines)":
                    f.loose["nodejs"] = (node.strip(), path + " (engines)")


def parse_version_file(f: Findings, path: str, text: str) -> None:
    value = text.strip().splitlines()[0].strip() if text.strip() else ""
    if path.endswith("runtime.txt"):
        f.add("python", value.removeprefix("python-"), path)
    elif path.endswith(".python-version"):
        if re.match(r"^\d", value):
            f.add("python", value, path)
        elif value:
            f.notes.append(f"{path}: '{value}' is not a CPython version; not checked")
    else:
        v = value.lstrip("v")
        v = NODE_CODENAMES.get(v.removeprefix("lts/").lower(), v)
        if re.match(r"^\d", v):
            f.add("nodejs", v, path)
        elif value:
            f.notes.append(f"{path}: '{value}' means whichever Node.js is current, so no version is checked; "
                           "pin a major (e.g. 20)")


def _os_ships(os_product: str, os_cycle: str, product: str) -> str | None:
    """The version of a runtime or database the OS release installs by default (python3 on Ubuntu 20.04: 3.8)."""
    try:
        if os_product == "ubuntu":
            series = {v: k for k, v in UBUNTU_CODENAMES.items()}.get(os_cycle)
            rec = json.loads((RAW_DIR / "distro" / "ubuntu.json").read_text())["series"].get(series or "", {})
        else:
            doc = json.loads((RAW_DIR / "distro" / "debian.json").read_text())
            suite = {v: k for k, v in doc["suite_versions"].items()}.get(os_cycle)
            rec = doc["suites"].get(suite or "", {})
    except (OSError, KeyError, json.JSONDecodeError):
        return None
    versions = (rec.get(product) or {}).get("versions") or []
    return versions[0] if versions else None


def scan_project(target: str | Path, name: str | None = None, exclude: list[str] | None = None,
                 components: dict[str, str] | None = None) -> Stack:
    """exclude: package names to leave out of the stack, as a lockstep.yml `exclude:` would (lockstep scan --exclude);
    components: versions to set, as its `components:` would (lockstep scan --set nodejs=14)."""
    files, default_name, source, early = collect_files(str(target))
    f = Findings()
    if not any(DEPENDENCY_FILE.search(p) for p in files):
        # bradtraversy/myflaskapp, smahesh29/Django-WebApp: "nothing the graph covers was found", and no reason
        f.notes.append(NO_DEPENDENCY_FILES)
    build_args = compose_build_args(files)
    override = None
    locks = []
    for path in sorted(files, key=lambda p: (p.count("/"), p)):
        text = files[path]
        base = path.rsplit("/", 1)[-1]
        if re.search(r"(^|/)(requirements[^/]*|requirements/[^/]+)\.txt$", path):
            parse_requirements(f, path, text)
        elif base == "pyproject.toml":
            parse_pyproject(f, path, text)
        elif base == "setup.cfg":
            parse_setup_cfg(f, path, text)
        elif base == "Pipfile":
            parse_pipfile(f, path, text)
        elif base in ("poetry.lock", "Pipfile.lock", "package-lock.json", "yarn.lock"):
            locks.append(path)
        elif base.startswith("Dockerfile") or base.endswith(".Dockerfile") or base == "Containerfile":
            parse_dockerfile(f, path, text, build_args)
        elif re.match(r"(docker-)?compose.*\.ya?ml$", base):
            parse_compose(f, path, text)
        elif base == "package.json":
            parse_package_json(f, path, text)
        elif base in ("runtime.txt", ".python-version", ".nvmrc", ".node-version"):
            parse_version_file(f, path, text)
        elif base.startswith("lockstep.y"):
            override = yaml.safe_load(text) or {}
        elif base == "setup.py":
            parse_setup_py(f, path, text)
        elif _optional_file(path):
            _optional(f, path, "", _req_names(_logical_lines(text)))
    # the project itself (-e .): named as it installs, its directory kept for the resolver and verify (lockstep/project.py)
    from .project import PROJECT_URL
    for sub, where, dev in f.local:
        f.dev = dev
        _keep_direct(f, _norm(_project_name(files, sub) or (default_name if sub == "." else sub.rsplit("/", 1)[-1])),
                     PROJECT_URL + ("" if sub == "." else "/" + sub))
    f.dev = False
    if f.direct:
        kept = [f"{n} (-e {'.' if u == PROJECT_URL else './' + u[len(PROJECT_URL) + 1:]}, the project's own code)"
                if u.startswith(PROJECT_URL) else f"{n} ({u})" for n, u in sorted(f.direct.items())]
        f.notes.append(f"{len(kept)} requirement{'s install' if len(kept) > 1 else ' installs'} from source, not PyPI, and "
                       f"{'stay' if len(kept) > 1 else 'stays'} in the pin set the resolver and verify install: "
                       + ", ".join(kept))
    if f.unnamed:
        f.notes.append(f"{len(f.unnamed)} requirement{'s install' if len(f.unnamed) > 1 else ' installs'} from source with "
                       "no name to give it (add #egg=<name>), so the resolver and verify leave it out: "
                       + ", ".join(f.unnamed[:4]))
    if exclude:
        override = dict(override or {})
        override["exclude"] = list(override.get("exclude") or []) + [_norm(x) for x in exclude]
    if components:
        override = dict(override or {})
        override["components"] = {**(override.get("components") or {}), **components}
    f.dev = None  # lock files settle versions; they say nothing about where a requirement belongs
    for path in locks:
        parse_lock(f, path, files[path])
    # npm packages only a JS lock file pins (webpack 4.41.3 under @vue/cli-service 4): not planned, but npm installs
    # them, so a curated Node.js break of theirs (webpack, react-scripts, node-sass) is checked at each Node.js step
    from .pins import node_facts
    facts = set(node_facts())
    npm_locked: set[str] = set()
    for path in locks:
        base = path.rsplit("/", 1)[-1]
        if base in ("package-lock.json", "yarn.lock"):
            for n, versions in js_lock_versions(base, files[path], facts).items():
                if ("npm", n) not in f.declared:
                    npm_locked |= {f"{n}@{v}" for v in versions}
    if npm_locked:
        f.notes.append(f"{', '.join(sorted(npm_locked))}: only in the lock file, not package.json, so not planned; a known "
                       "Node.js break of theirs is checked at each Node.js step")
    # a lock file settles what a manifest left open (a range or no version)
    for product in sorted(set(f.loose) | set(f.unpinned)):
        if product in f.locked:
            version, lock = f.locked[product]
            f.add(product, version, f"{lock} (locks {version})")
    for pkg, text in list(f.pins.items()):
        req = Requirement(text)
        if pkg in f.locked and not any(s.operator in ("==", "===") for s in req.specifier):
            f.pins[pkg] = f"{pkg}=={f.locked[pkg][0]}" + (f"; {req.marker}" if req.marker is not None else "")
    # A Python lock file's indirect pins are installed too (Werkzeug and Jinja2 under Flask): they join the pin set the
    # resolver checks, and the stack when the graph covers them, so a step can't silently pick a newer Werkzeug than
    # the app ever ran with. (npm installs each package's dependencies under it: package-lock.json's aren't planned.)
    indirect, planned = [], []
    for locked_name, (version, lock) in sorted(f.locked.items()):  # not `name`: that is this function's argument
        if not lock.endswith(("poetry.lock", "Pipfile.lock")) or locked_name in f.pins:
            continue
        try:
            spec = SpecifierSet(f"=={version}")
        except InvalidSpecifier:
            continue
        f.dev = locked_name in f.locked_dev
        f.pin(locked_name, spec)
        indirect.append(locked_name)
        f.lock_only.add(locked_name)
        product = ALIASES.get(locked_name, locked_name)
        if product in f.index and f.index[product]["ecosystem"] == "pypi" and product not in f.found:
            f.add(product, version, f"{lock} (indirect, locks {version})")
            planned.append(product)
    f.dev = None
    if indirect:
        f.notes.append(f"{len(indirect)} indirect pins from the lock file join the pin set the resolver checks"
                       + (f"; {len(planned)} of them are in the graph and planned: {', '.join(planned[:8])}"
                          + (", ..." if len(planned) > 8 else "") if planned else ""))

    # runtimes installed with apt come from the OS release: python3 on Ubuntu 20.04 is Python 3.8
    os_found = next(((p, f.found[p][0]) for p in ("ubuntu", "debian") if p in f.found and f.found[p][0] != "?"), None)
    for product, (cycle, provided_by, where) in list(f.found.items()):
        if cycle == "?" and os_found:
            shipped = _os_ships(os_found[0], os_found[1], product)
            if shipped:
                f.found[product] = (shipped, "os", f"{where}, which {f.index[os_found[0]]['title']} {os_found[1]} ships")
    # ... even when another file names the runtime too: postmanlabs/httpbin's runtime.txt says Python 3.6 (for Heroku),
    # and its Dockerfile, on ubuntu:18.04, installs python3-pip, so Python is Ubuntu's 3.6 and moves with Ubuntu; a plan
    # that took Ubuntu to 24.04 and kept Python at 3.6 described a stack that can't exist. Not when Python comes from an
    # image (FROM python:3.9 with apt's python3-pip beside it: the app runs the image's Python)
    for product, (named, where) in f.apt.items():
        cycle, provided_by, said = f.found.get(product, ("?", "os", ""))
        if not os_found or cycle == "?" or provided_by == "os" or "(image " in said:
            continue
        os_title = f"{f.index[os_found[0]]['title']} {os_found[1]}"
        shipped = named or _os_ships(os_found[0], os_found[1], product)
        if not shipped or not f.cycle_of(product, shipped):
            continue
        shipped = f.cycle_of(product, shipped)
        if shipped == cycle:
            f.found[product] = (cycle, "os", f"{said}; {where} installs it from {os_title}'s packages, so it moves with "
                                f"the OS")
        else:
            f.found[product] = (shipped, "os", f"{where}, which {os_title} ships")
            f.notes.append(f"{said} names {f.index[product]['title']} {cycle}, but {where} installs {os_title}'s "
                           f"{shipped}: planned as the Dockerfile's, the deploy the OS comes from (set {product} in a "
                           "lockstep.yml for the other)")

    comps = {}
    unknown = {}
    notes = list(early)
    for product, (cycle, provided_by, where) in f.found.items():
        if cycle == "?":
            continue
        known = known_cycles(product)
        if known and cycle not in known:
            oldest = min(known, key=lambda c: Version(c))
            unknown[product] = Component(cycle, provided_by)
            if Version(cycle) < Version(oldest) if re.match(r"^\d+(\.\d+)*$", cycle) else True:
                notes.append(f"{product} {cycle} ({where}) is older than the graph covers ({oldest} and later): kept, and a "
                             "plan moves it into the graph first, in a step flagged UNVERIFIED, or says why it can't")
            else:
                notes.append(f"{product} {cycle} ({where}) is not a release line the graph has: kept; a plan will say what "
                             "to do")
            continue
        comps[product] = Component(cycle, provided_by)
        notes.append(f"{product} {cycle} from {where}")
    for product, (spec, where) in sorted(f.loose.items()):
        if product in comps:
            cycle = comps[product].cycle
            low = f.lower.get(product) if product not in f.newest else None
            low = low if low and resolve_cycle(product, _release(product, low)) == cycle else None
            notes.append(f"{product}: {where} gives a range ({spec}), not a version; assumed {cycle}"
                         + (_lower_bound_text(product, cycle, low) if low else
                            ", the newest line it allows, as pip installs it " if product in f.newest else
                            ", the oldest it allows ")
                         + ("(set it with --set nodejs=<version>)" if product == "nodejs" else
                            "(pin it, or commit a lock file)"))
    if f.unpinned:
        names = sorted(f.unpinned)
        notes.append(f"{len(names)} packages in the catalog have no version ({', '.join(f'{n} in {f.unpinned[n]}' for n in names[:6])}"
                     f"{' …' if len(names) > 6 else ''}); left out (pin them, or commit a lock file)")
    kinds = {f.index[p]["ecosystem"] for p in comps}
    # found, but older than the graph (lucyparsons/OpenOversight's python:3.5-buster): its own note says so, never
    # "no Python version found" beside it
    if "pypi" in kinds and "python" not in comps and "python" not in unknown:
        notes.append("no Python version found (e.g. FROM python:slim), so Python compatibility is not checked; "
                     "set it in a lockstep.yml")
    if "npm" in kinds and "nodejs" not in comps and "nodejs" not in unknown:
        floor = f.node_floor
        notes.append("no Node.js version found" + (f" ({floor[1]}'s engines gives only a floor, {floor[0]}, older than the "
                                                   "graph covers, which says which Node.js the code allows, not which one "
                                                   "runs it)" if floor else "")
                     + ", so Node.js compatibility is not checked; set it with --set nodejs=<version> or in a lockstep.yml")
    if f.unknown:
        names = sorted(f.unknown)
        notes.append(f"{len(names)} packages not in the catalog, not checked: " + ", ".join(names[:12]) + (" …" if len(names) > 12 else ""))
    if f.other_images:
        imgs = sorted(f.other_images)
        notes.append(f"{len(imgs)} images outside the catalog, not checked: " + ", ".join(imgs[:8]) + (" …" if len(imgs) > 8 else ""))
    if f.unparsed:
        where = sorted(set(f.unparsed))
        notes.append(f"{len(f.unparsed)} requirement lines could not be parsed, skipped ({', '.join(where[:4])})")
    os_present = any(p in comps for p in ("ubuntu", "debian"))
    for product, (cycle, provided_by, where) in f.found.items():
        if cycle == "?" and provided_by == "os":
            notes.append(f"{product} comes from the OS packages ({where}), but the OS release is unknown; set its "
                         "version in lockstep.yml")
    if override:
        for product in override.get("exclude") or []:
            comps.pop(product, None)
            unknown.pop(product, None)
        for product, value in (override.get("components") or {}).items():
            if isinstance(value, dict):
                comps[product] = Component(str(value["cycle"]), value.get("provided_by", "self"))
            else:
                comps[product] = Component(str(value), "os" if product in ("ubuntu", "debian") else "self")
        asked = ([f"--exclude {','.join(exclude)}"] if exclude else []) + \
            [f"--set {','.join(f'{k}={v}' for k, v in components.items())}"] if components else \
            ([f"--exclude {','.join(exclude)}"] if exclude else [])
        from_file = set(override) - ({"exclude"} if exclude else set()) - ({"components"} if components else set())
        notes.append("applied " + " and ".join((["lockstep.yml overrides"] if from_file else []) + asked))
        set_now = set((override.get("components") or {}))
        notes[:] = [n for n in notes if not (("no Node.js version found" in n and "nodejs" in set_now)
                                             or ("no Python version found" in n and "python" in set_now))]
    if comps and not os_present:
        notes.append("no Ubuntu or Debian release found (the base image or host OS is outside the catalog, or "
                     "unnamed); runtimes are treated as self-installed")
    notes += [n for n in f.notes if n not in notes]
    for product in list(unknown):
        if product in comps:  # a lockstep.yml override set a covered version
            del unknown[product]
    # the installer's own tools are the environment's, not the app's: never planned, never checked as app packages
    # (codingforentrepreneurs/eCommerce pins setuptools 36.6 and pip 9: a plan moved them, and verify imported pip)
    tools = sorted(n for n in INSTALLER_TOOLS if n in comps or n in unknown or n in f.pins)
    for n in tools:
        comps.pop(n, None)
        unknown.pop(n, None)
        f.pins.pop(n, None)
    if tools:
        notes.append(f"{', '.join(tools)}: the installer's own tools, which the environment provides, not app packages: "
                     "left out of the plan and its checks")
    by_file = {n for n, flags in f.devness.items() if flags and all(flags) and (n in comps or n in unknown or n in f.pins)}
    by_name = {n for n in set(comps) | set(unknown) | set(f.pins) if dev_tool(n)} - by_file
    # a development tool by name that the app loads (in a requirements file production installs, too) is planned
    used = app_uses(source, sorted(by_name))
    if used:
        by_name -= set(used)
        notes.append(f"{', '.join(sorted(used))}: a development tool by name, but the app loads "
                     f"{'it' if len(used) == 1 else 'them'} ({', '.join(f'{n} in {w}' for n, w in sorted(used.items()))}), "
                     f"so plans move {'it' if len(used) == 1 else 'them'} with the rest instead of setting {'it' if len(used) == 1 else 'them'} aside")
    dev = sorted(by_file | by_name)
    if dev and len([p for p in dev if p in comps or p in unknown]) < len(comps) + len(unknown):
        why = ([f"only in dev requirement files: {', '.join(sorted(by_file)[:6])}{', ...' if len(by_file) > 6 else ''}"]
               if by_file else []) + ([f"development tools by name: {', '.join(sorted(by_name)[:6])}"
                                       f"{', ...' if len(by_name) > 6 else ''}"] if by_name else [])
        notes.append(f"{len(dev)} development-only requirements ({'; '.join(why)}): plans set them aside")
    else:
        dev = []
    for i, n in enumerate(notes):  # one set aside moves in no step: say so where the scan said a plan moves it
        m = re.match(r"([\w.-]+) \S+ \(.*\) is older than the graph covers", n)
        if m and m.group(1) in dev:
            notes[i] = n.split(": kept, and a plan")[0] + ": kept, and set aside with the development-only requirements, " \
                "so no plan moves it"
    # Optional requirement files and extras: what they name that no file the scan reads does. Not planned or verified,
    # so say so (calibre-web's optional-requirements.txt and setup.cfg extras hid Flask-Dance, which caps SQLAlchemy)
    read = set(f.pins) | set(f.direct)
    unread: dict[str, str] = {}  # normalized name -> as written
    sources: dict[str, list[str]] = {}  # file -> its extras with packages not read ("" for a whole file)
    in_code = []  # setup.py files whose extras_require is built in code: there, but not listed
    optional_files = {p for p, e, _ in f.optional if e == ""}
    for path, extra, names in f.optional:
        here = path.rsplit("/", 1)[0] if "/" in path else ""
        txt = f.extras_in_code.get(path) or []
        if names is None and txt and all(os.path.normpath(os.path.join(here, t)) in files
                                         and os.path.normpath(os.path.join(here, t)) not in optional_files for t in txt):
            continue  # built in code from requirements files the scan reads anyway: read
        left = [n for n in (names or []) if _norm(n) not in read and not dev_tool(_norm(n)) and _norm(n) not in INSTALLER_TOOLS]
        if names is None:
            in_code.append(path)
        if left or names is None:
            sources.setdefault(path, []).append(extra)
            for n in left:
                unread.setdefault(_norm(n), n)
    not_read = None
    # an install_requires built in code (read from a file, or put together in a function): not read, unless the code
    # names a requirements file the scan reads anyway (`open("requirements.txt").read().splitlines()`)
    requires_in_code = []
    for path, txt in f.requires_in_code:
        here = path.rsplit("/", 1)[0] if "/" in path else ""
        if not any(os.path.normpath(os.path.join(here, t.strip())) in files for t in txt):
            requires_in_code.append(path)
    if requires_in_code:
        notes.append(f"install_requires not read: {' and '.join(requires_in_code)} "
                     f"build{'s' if len(requires_in_code) == 1 else ''} it in code, which the scan doesn't run, so what it "
                     "adds is left out of plans and verify; if the app runs with it, list it in requirements.txt and "
                     "check again")
    if sources or requires_in_code:
        where = [p if extras == [""] else f"{p}'s extras ({', '.join(e for e in extras if e and e != 'extras_require') or 'extras_require'})"
                 for p, extras in sources.items()]
        names = sorted(unread.values(), key=str.lower)
        not_read = {"sources": where, "names": names, "in_code": sorted(set(in_code)), "requires_in_code": requires_in_code}
    if sources:
        said = (f"{len(names)} package{'s' if len(names) != 1 else ''} that no file the scan reads lists: {', '.join(names)}"
                if names else "packages")
        notes.append(f"optional dependencies not read: {' and '.join(where)} add {said}"
                     + (f" ({', '.join(sorted(set(in_code)))} builds its extras in code, so those aren't listed)" if in_code else "")
                     + ". Plans and verify leave them out; if the app runs with them, add them to requirements.txt and "
                       "check again")
    st = Stack(name=name or override and override.get("name") or default_name, components=comps,
               description=f"scanned from {source}", source=source, notes=notes, unknown=unknown,
               pins={n: t for n, t in sorted(f.pins.items()) if n not in (override or {}).get("exclude", [])}, dev=dev,
               lock_only=sorted(n for n in f.lock_only if n in f.pins), npm_locked=sorted(npm_locked),
               settings=settings_read(source, (set(comps) | set(unknown) | set(f.pins)) - set(dev)))
    st.declared = f.declared  # not saved; used by scripts/coverage.py
    st.not_read = not_read    # not saved; check's "Not read:" line
    return st
