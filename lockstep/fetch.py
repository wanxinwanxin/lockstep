"""Fetch public release and compatibility data into data/raw/.

Every file in data/raw/ is a compact extract of one public API response,
with the URL it came from and when it was retrieved. `lockstep build` reads
only these files, so the graph can be rebuilt offline and every edge points
back to a public source.

Sources (all public, no keys):
  - endoflife.date API v1: release cycles, release dates, end-of-life dates
  - PyPI JSON API: wheels, classifiers, requires_python, requires_dist
  - npm registry: engines and peerDependencies per version
  - Launchpad API (Ubuntu) and sources.debian.org API (Debian): which
    Python, Node.js and PostgreSQL each OS release ships
  - Django documentation: the oldest PostgreSQL each Django release supports
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from packaging.requirements import InvalidRequirement, Requirement
from packaging.specifiers import InvalidSpecifier, SpecifierSet
from packaging.version import InvalidVersion, Version

from .catalog import RAW_DIR, load_catalog

USER_AGENT = "lockstep/0.1 (+https://github.com/wanxinwanxin/lockstep)"


def _get(url: str, accept: str | None = None, retries: int = 3) -> bytes:
    headers = {"User-Agent": USER_AGENT}
    if accept:
        headers["Accept"] = accept
    last: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                raise
            last = exc
        except Exception as exc:  # network hiccup: retry
            last = exc
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET {url} failed: {last}")


def get_json(url: str, accept: str | None = None):
    return json.loads(_get(url, accept))


def wheel_requires(files: list) -> tuple[list[str], str | None, str] | None:
    """Requires-Dist and Requires-Python from a release's wheel METADATA (PEP 658: PyPI serves it as <wheel>.metadata;
    else the wheel itself, if small). PyPI's JSON API takes a release's metadata from its first uploaded file, so a
    release whose sdist went up first (alembic 1.7 to 1.12) shows no requirements there at all. None: no wheel."""
    wheels = sorted((f for f in files if f.get("packagetype") == "bdist_wheel" and not f.get("yanked")),
                    key=lambda f: ("none-any" not in f["filename"], "linux" not in f["filename"], f["filename"]))
    for f in wheels[:3]:
        text = None
        try:
            text = _get(f["url"] + ".metadata", retries=2).decode("utf-8", "replace")
        except Exception:
            if f.get("size", 0) < 20_000_000:
                import io
                import zipfile
                try:
                    z = zipfile.ZipFile(io.BytesIO(_get(f["url"], retries=2)))
                    meta = next(n for n in z.namelist() if n.endswith(".dist-info/METADATA"))
                    text = z.read(meta).decode("utf-8", "replace")
                except Exception:
                    text = None
        if text is None:
            continue
        head = text.split("\n\n", 1)[0]
        reqs = [ln.split(":", 1)[1].strip() for ln in head.splitlines() if ln.startswith("Requires-Dist:")]
        rp = next((ln.split(":", 1)[1].strip() for ln in head.splitlines() if ln.startswith("Requires-Python:")), None)
        return [r for r in reqs if "extra ==" not in r], rp or None, f["filename"]
    return None


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def _write(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=1, sort_keys=True) + "\n")


def _cycle_key(version: str, cycle: str) -> str | None:
    try:
        v = Version(version)
    except InvalidVersion:
        return None
    if v.is_prerelease or v.is_devrelease:
        return None
    if cycle == "major":
        return str(v.major)
    return f"{v.major}.{v.minor}"


def _ge(a: str, b: str) -> bool:
    try:
        return Version(a) >= Version(b)
    except InvalidVersion:
        return False


# --------------------------------------------------------------------------
# endoflife.date
# --------------------------------------------------------------------------

def fetch_endoflife(product: str) -> None:
    url = f"https://endoflife.date/api/v1/products/{product}"
    data = get_json(url)["result"]
    releases = []
    for r in data["releases"]:
        releases.append({
            "cycle": r["name"],
            "codename": r.get("codename"),
            "label": r.get("label"),
            "released": r.get("releaseDate"),
            "lts": bool(r.get("isLts")),
            "eol": r.get("eolFrom"),
            "eoas": r.get("eoasFrom"),
            "eoes": r.get("eoesFrom"),
            "latest": (r.get("latest") or {}).get("name"),
            "custom": r.get("custom") or {},
        })
    _write(RAW_DIR / "endoflife" / f"{product}.json", {
        "source": url,
        "page": f"https://endoflife.date/{product}",
        "retrieved": _now(),
        "releases": releases,
    })


# --------------------------------------------------------------------------
# PyPI
# --------------------------------------------------------------------------

_PY_CLASSIFIER = re.compile(r"^Programming Language :: Python :: (3\.\d+)$")
_DJ_CLASSIFIER = re.compile(r"^Framework :: Django :: (\d+\.\d+)$")
_CP_TAG = re.compile(r"^cp3(\d+)$")


def major_first(project: dict) -> dict[str, str]:
    """The upload date of each major version's first non-yanked release ({"0": "2010-04-16", "1": "2018-04-26", ...})."""
    out: dict[str, str] = {}
    for version, files in project["releases"].items():
        if not files or all(f.get("yanked") for f in files):
            continue
        try:
            v = Version(version)
        except InvalidVersion:
            continue
        if v.is_prerelease:
            continue
        day = min(f["upload_time"] for f in files)[:10]
        key = str(v.major)
        if key not in out or day < out[key]:
            out[key] = day
    return dict(sorted(out.items(), key=lambda kv: int(kv[0])))


def fetch_pypi(package: str, since: str, cycle: str = "minor") -> None:
    url = f"https://pypi.org/pypi/{package}/json"
    project = get_json(url)
    django_eol = RAW_DIR / "endoflife" / "django.json"
    django_lines = [r["cycle"] for r in json.loads(django_eol.read_text())["releases"]] if django_eol.exists() else []
    by_cycle: dict[str, list[tuple[Version, str, list]]] = {}
    for version, files in project["releases"].items():
        if not files or all(f.get("yanked") for f in files):
            continue
        key = _cycle_key(version, cycle)
        if key is None or not _ge(key, since):
            continue
        by_cycle.setdefault(key, []).append((Version(version), version, files))

    cycles = []
    for key in sorted(by_cycle, key=Version):
        # minor and major lines alike split where a later patch drops a Python (isort 5.0 ran on 3.6, 5.13 needs 3.8)
        groups = _split_by_support(package, sorted(by_cycle[key]), django_lines)
        for gi, entries in enumerate(groups):
            first_files = entries[0][2]
            latest_v, latest, files = entries[-1]
            released = min(f["upload_time"] for f in first_files)[:10]
            vurl = f"https://pypi.org/pypi/{package}/{latest}/json"
            vjson = get_json(vurl)
            info = vjson["info"]
            from_wheel = None
            if not info.get("requires_dist"):  # the JSON API reads the first uploaded file: an sdist may say nothing
                from_wheel = wheel_requires(vjson.get("urls") or [])
                if from_wheel:
                    info = {**info, "requires_dist": from_wheel[0], "requires_python": info.get("requires_python") or from_wheel[1]}
            classifiers = info.get("classifiers") or []
            py_classifiers = sorted({m.group(1) for c in classifiers if (m := _PY_CLASSIFIER.match(c))}, key=Version)
            dj_classifiers = sorted({m.group(1) for c in classifiers if (m := _DJ_CLASSIFIER.match(c))}, key=Version)
            # Linux wheels only: every deployment here is a Linux server or container
            wheel_tags = sorted({f["python_version"] for f in _linux_wheels(files)})
            abi3 = any("abi3" in f["filename"] for f in _linux_wheels(files))
            cycles.append({
                # A release line splits only where a later patch drops a Python an earlier one supported;
                # each part is then named by its last patch (psycopg2-binary 2.9.9, 2.9.10, ...)
                "cycle": key if len(groups) == 1 else latest,
                "line": key,
                "first": entries[0][1],
                "latest": latest,
                "latest_released": min(f["upload_time"] for f in files)[:10],
                "released": released,
                "requires_python": info.get("requires_python") or None,
                "requires_dist": [d for d in (info.get("requires_dist") or []) if "extra ==" not in d],
                "python_classifiers": py_classifiers,
                "django_classifiers": dj_classifiers,
                "wheel_tags": wheel_tags,
                "abi3": abi3,
                "source": f"https://pypi.org/project/{package}/{latest}/",
                **({"requires_from": f"wheel METADATA ({from_wheel[2]})"} if from_wheel and from_wheel[0] else {}),
            })
            time.sleep(0.05)
    _write(RAW_DIR / "pypi" / f"{package}.json", {
        "source": url,
        "page": f"https://pypi.org/project/{package}/",
        "retrieved": _now(),
        "cycles": cycles,
        "major_first": major_first(project),
    })


def _linux_wheels(files: list) -> list[dict]:
    """Wheels that install on a Linux server or container: manylinux/musllinux builds, or pure Python."""
    return [f for f in files if f.get("packagetype") == "bdist_wheel"
            and ("linux" in f["filename"] or f["filename"].endswith("-any.whl"))]


def _wheel_support(files: list) -> frozenset[int] | None:
    """CPython 3 minors with a Linux binary wheel, or None (pure Python, or no Linux wheels: a source build,
    e.g. psycopg2, whose Windows-only wheels say nothing about Linux)."""
    wheels = _linux_wheels(files)
    cp = {int(f["python_version"][3:]) for f in wheels
          if f["python_version"].startswith("cp3") and f["python_version"][3:].isdigit()}
    if not cp:
        return None
    if any("abi3" in f["filename"] for f in wheels):
        return frozenset(range(min(cp), 16))
    return frozenset(cp)


_PY_MINORS = range(0, 16)


def _declared_support(files: list, info: dict | None, django_lines: list[str]) -> tuple:
    """What one release declares it supports: (Python 3 minors, Django lines).

    Python: binary wheels when it has any, else classifiers, else requires_python.
    Django: classifiers when it has any, else its requires_dist specifier. None = no statement.
    """
    py = _wheel_support(files)
    dj = None
    if info is not None:
        classifiers = info.get("classifiers") or []
        if py is None:
            cls = {int(m.group(1).split(".")[1]) for c in classifiers if (m := _PY_CLASSIFIER.match(c))}
            if cls:
                py = frozenset(cls)
            elif info.get("requires_python"):
                try:
                    spec = SpecifierSet(info["requires_python"].rstrip(", "))
                    py = frozenset(n for n in _PY_MINORS if spec.contains(f"3.{n}.0", prereleases=True))
                except InvalidSpecifier:
                    pass
        djc = {m.group(1) for c in classifiers if (m := _DJ_CLASSIFIER.match(c))}
        if djc:
            dj = frozenset(djc)
        else:
            for d in info.get("requires_dist") or []:
                try:
                    req = Requirement(d)
                except InvalidRequirement:
                    continue
                if req.name.lower() == "django" and "extra" not in str(req.marker or ""):
                    dj = frozenset(x for x in django_lines if req.specifier.contains(f"{x}.0", prereleases=True))
                    break
    return py, dj


def _covers(new: tuple, old: tuple) -> bool:
    """Does a later patch still support everything an earlier one did? (None means it made no statement.)"""
    return all(n is None or o is None or n >= o for n, o in zip(new, old))


def _split_by_support(package: str, entries: list, django_lines: list[str]) -> list[list]:
    """Split one release line wherever a later patch drops support an earlier patch declared.

    Example: djangorestframework 3.15.0 and 3.15.1 declare Django 3.0-5.0, 3.15.2 only 4.2-5.0, so
    the 3.15 line becomes two release nodes, 3.15.1 and 3.15.2. Metadata is read for the first and
    last patch; only when the last does not cover the first is every patch read.
    """
    def info(version: str) -> dict:
        return get_json(f"https://pypi.org/pypi/{package}/{version}/json")["info"]

    if len(entries) == 1:
        return [entries]
    first = _declared_support(entries[0][2], info(entries[0][1]), django_lines)
    last = _declared_support(entries[-1][2], info(entries[-1][1]), django_lines)
    infos: dict[str, dict | None] = {}
    if not _covers(last, first):
        for e in entries:
            infos[e[1]] = info(e[1])
            time.sleep(0.05)
    groups: list[list] = []
    support = None
    for entry in entries:
        s = _declared_support(entry[2], infos.get(entry[1]), django_lines)
        if groups and (support is None or _covers(s, support)):
            groups[-1].append(entry)
            support = tuple(n if n is not None else o for n, o in zip(s, support))
        else:
            groups.append([entry])
            support = s
    return groups


# --------------------------------------------------------------------------
# npm
# --------------------------------------------------------------------------

def fetch_npm(package: str, since: str, cycle: str = "major") -> None:
    url = f"https://registry.npmjs.org/{package}"
    doc = get_json(url, accept="application/vnd.npm.install-v1+json")
    by_major: dict[str, list[tuple[Version, str, dict]]] = {}
    for version, meta in doc["versions"].items():
        key = _cycle_key(version, cycle)
        if key is None or not _ge(key, since):
            continue
        by_major.setdefault(key, []).append((Version(version), version, meta))
    cycles = []
    for key in sorted(by_major, key=Version):
        entries = sorted(by_major[key])
        first = entries[0][1]
        latest_v, latest, meta = entries[-1]
        cycles.append({
            "cycle": key,
            "first": first,
            "latest": latest,
            "engines_node": (meta.get("engines") or {}).get("node"),
            "peer": meta.get("peerDependencies") or {},
            "deprecated": meta.get("deprecated"),
            "source": f"https://www.npmjs.com/package/{package}/v/{latest}",
        })
    _write(RAW_DIR / "npm" / f"{package}.json", {
        "source": url,
        "page": f"https://www.npmjs.com/package/{package}",
        "retrieved": _now(),
        "cycles": cycles,
    })


# --------------------------------------------------------------------------
# Distributions: what each OS release ships
# --------------------------------------------------------------------------

def _launchpad_sources(name: str, exact: bool = True) -> list[dict]:
    url = (
        "https://api.launchpad.net/1.0/ubuntu/+archive/primary?ws.op=getPublishedSources"
        f"&source_name={name}&exact_match={'true' if exact else 'false'}&pocket=Release&status=Published"
    )
    out = []
    while url:
        page = get_json(url)
        out.extend(page["entries"])
        url = page.get("next_collection_link")
    return out


def fetch_ubuntu_ships(catalog: dict) -> None:
    runtime = catalog["runtime"]
    database = catalog["database"]
    ships: dict[str, dict[str, dict]] = {}

    def add(series: str, product: str, version: str, source_pkg: str, url: str, component: str | None = None) -> None:
        ships.setdefault(series, {}).setdefault(product, {"versions": [], "packages": [], "components": [], "source": url})
        rec = ships[series][product]
        if version not in rec["versions"]:
            rec["versions"].append(version)
            rec["packages"].append(source_pkg)
            rec["components"].append(component)  # main, or universe (community-maintained)

    for product, spec in runtime.items():
        src = spec["distro_source"]
        lp_url = f"https://launchpad.net/ubuntu/+source/{src}"
        for e in _launchpad_sources(src):
            series = e["distro_series_link"].rsplit("/", 1)[1]
            ver = e["source_package_version"]
            m = re.match(r"^(?:\d+:)?(\d+)\.(\d+)", ver)
            if not m:
                continue
            cyc = f"{m.group(1)}.{m.group(2)}" if spec.get("cycle", "minor") == "minor" else m.group(1)
            add(series, product, cyc, f"{src} {ver}", lp_url, e.get("component_name"))
    for product, spec in database.items():
        pat = re.compile("^" + spec["distro_source_pattern"] + "$")
        for e in _launchpad_sources(spec.get("distro_source_prefix", product), exact=False):
            m = pat.match(e["source_package_name"])
            if not m:
                continue
            ver = _db_cycle(spec, m.group(1) if m.groups() and m.group(1) else e["source_package_version"])
            if not ver:
                continue
            series = e["distro_series_link"].rsplit("/", 1)[1]
            add(series, product, ver, f"{e['source_package_name']} {e['source_package_version']}",
                f"https://launchpad.net/ubuntu/+source/{e['source_package_name']}", e.get("component_name"))
    _write(RAW_DIR / "distro" / "ubuntu.json", {
        "source": "https://api.launchpad.net/1.0/ubuntu/+archive/primary (getPublishedSources, pocket=Release)",
        "retrieved": _now(),
        "series": ships,
    })


def _db_cycle(spec: dict, version: str) -> str | None:
    """A database's release line from a source name or package version: 14, 9.6, 8.0, 10.11."""
    m = re.match(r"^(?:\d+:)?(\d+)(?:\.(\d+))?", version)
    if not m:
        return None
    major = int(m.group(1))
    if spec.get("cycle", "major") == "major" and not (spec.get("eol") == "postgresql" and major < 10):
        return m.group(1)
    return f"{m.group(1)}.{m.group(2) or 0}"


def _debian_names(product: str, spec: dict) -> list[str]:
    if product == "postgresql":
        return ["postgresql-9.6"] + [f"postgresql-{n}" for n in range(10, 21)]
    return list(spec.get("debian_sources", []))


DEBIAN_SUITES = {
    "buster": "10", "bullseye": "11", "bookworm": "12", "trixie": "13", "forky": "14",
}


def fetch_debian_ships(catalog: dict) -> None:
    ships: dict[str, dict[str, dict]] = {}

    def add(suite: str, product: str, version: str, pkg: str, url: str) -> None:
        if suite not in DEBIAN_SUITES:
            return
        ships.setdefault(suite, {}).setdefault(product, {"versions": [], "packages": [], "source": url})
        rec = ships[suite][product]
        if version not in rec["versions"]:
            rec["versions"].append(version)
            rec["packages"].append(pkg)

    for product, spec in catalog["runtime"].items():
        src = spec["distro_source"]
        url = f"https://sources.debian.org/api/src/{src}/"
        for v in get_json(url)["versions"]:
            m = re.match(r"^(?:\d+:)?(\d+)\.(\d+)", v["version"])
            if not m:
                continue
            cyc = f"{m.group(1)}.{m.group(2)}" if spec.get("cycle", "minor") == "minor" else m.group(1)
            for suite in v["suites"]:
                add(suite, product, cyc, f"{src} {v['version']}", f"https://tracker.debian.org/pkg/{src}")
    for product, spec in catalog["database"].items():
        pat = re.compile("^" + spec["distro_source_pattern"] + "$")
        for name in _debian_names(product, spec):
            try:
                doc = get_json(f"https://sources.debian.org/api/src/{name}/")
            except urllib.error.HTTPError:
                continue
            if "versions" not in doc:
                continue
            m = pat.match(name)
            for v in doc["versions"]:
                ver = _db_cycle(spec, m.group(1) if m and m.groups() and m.group(1) else v["version"])
                if not ver:
                    continue
                for suite in v["suites"]:
                    add(suite, product, ver, f"{name} {v['version']}", f"https://tracker.debian.org/pkg/{name}")
    _write(RAW_DIR / "distro" / "debian.json", {
        "source": "https://sources.debian.org/api/src/<package>/",
        "retrieved": _now(),
        "suites": ships,
        "suite_versions": DEBIAN_SUITES,
    })


# --------------------------------------------------------------------------
# Django documentation: PostgreSQL floor per Django release
# --------------------------------------------------------------------------

_DB_FLOORS = {
    "postgresql": re.compile(r"supports\s+PostgreSQL\s+(\d+(?:\.\d+)*)\s+and\s+higher", re.I),
    "mysql": re.compile(r"supports\s+MySQL\s+(\d+(?:\.\d+)*)\s+and\s+higher", re.I),
    "mariadb": re.compile(r"supports\s+MariaDB\s+(\d+(?:\.\d+)*)\s+and\s+higher", re.I),
}


def fetch_django_databases() -> None:
    eol = json.loads((RAW_DIR / "endoflife" / "django.json").read_text())
    floors = {}
    for r in eol["releases"]:
        cyc = r["cycle"]
        if not _ge(cyc, "1.11"):
            continue
        url = f"https://docs.djangoproject.com/en/{cyc}/ref/databases/"
        try:
            html = _get(url).decode("utf-8", "replace")
        except Exception as exc:  # docs for a release may be missing
            print(f"  django docs {cyc}: {exc}", file=sys.stderr)
            continue
        text = re.sub(r"<[^>]+>", " ", html)
        text = re.sub(r"\s+", " ", text)
        found = {}
        for db, pat in _DB_FLOORS.items():
            m = pat.search(text)
            if m:
                found[f"{db}_min"] = m.group(1)
        if found:
            floors[cyc] = {**found, "source": url}
        time.sleep(0.1)
    _write(RAW_DIR / "docs" / "django-databases.json", {
        "source": "https://docs.djangoproject.com/en/<release>/ref/databases/",
        "retrieved": _now(),
        "floors": floors,
    })


# --------------------------------------------------------------------------

def fetch_all(only: list[str] | None = None) -> None:
    catalog = load_catalog()
    want = set(only or [])

    def wanted(name: str) -> bool:
        return not want or name in want

    for group in ("os", "runtime", "database"):
        for name, spec in catalog[group].items():
            if wanted(name):
                print(f"endoflife.date: {spec['eol']}")
                fetch_endoflife(spec["eol"])
    for name, spec in catalog["pypi"].items():
        if spec.get("eol") and wanted(name):
            print(f"endoflife.date: {spec['eol']}")
            fetch_endoflife(spec["eol"])
        if wanted(name):
            print(f"PyPI: {name}")
            fetch_pypi(name, spec["since"], spec.get("cycle", "minor"))
    for name, spec in catalog["npm"].items():
        if spec.get("eol") and wanted(name):
            print(f"endoflife.date: {spec['eol']}")
            fetch_endoflife(spec["eol"])
        if wanted(name):
            print(f"npm: {name}")
            fetch_npm(name, spec["since"], spec.get("cycle", "major"))
    if wanted("ubuntu"):
        print("Launchpad: Ubuntu packages")
        fetch_ubuntu_ships(catalog)
    if wanted("debian"):
        print("sources.debian.org: Debian packages")
        fetch_debian_ships(catalog)
    if wanted("django"):
        print("Django docs: database floors")
        fetch_django_databases()
