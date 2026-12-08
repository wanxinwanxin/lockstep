"""A plan's steps checked against the project's own pins, two ways the graph alone can't.

1. Pins outside the catalog (sqlparse, django-allauth). A release a step moves to may require a newer one (Django 4.2
   needs sqlparse>=0.3.1), so the step raises it. And each such pin's own PyPI metadata says which Python and Django it
   supports; it is read with the same rules the graph is built with (lockstep/build.py), at the steps that move them.
2. An independent resolver: `uv pip compile` on the project's whole pin set with the step applied, for Linux and the
   step's Python. A step it can't resolve is BLOCKED and names the conflicting pin; it is never called checked.

Needs the network (PyPI) and uv (a dependency: `pip install -e .` installs it). Without them, every step says so.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from packaging.requirements import InvalidRequirement, Requirement
from packaging.specifiers import SpecifierSet
from packaging.version import InvalidVersion, Version

from . import graph as G
from .build import _django_undeclared, _open_spec, _python_compat, _python_undeclared, _req_compat
from .catalog import CURATED_DIR, product_index
from .fetch import _DJ_CLASSIFIER, _PY_CLASSIFIER, _linux_wheels
from .stack import resolve_cycle

CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "lockstep" / "pypi"
PLATFORM = "x86_64-unknown-linux-gnu"  # every deployment here is a Linux server or container
# A package's "Framework :: X" classifier says it plugs into X even when it declares no versions of it
FRAMEWORKS = {"Django": "django", "Flask": "flask", "Wagtail": "wagtail", "Celery": "celery", "FastAPI": "fastapi",
              "Pytest": "pytest", "Pydantic": "pydantic", "Sphinx": "sphinx"}


def _norm(name: str) -> str:
    return name.lower().replace("_", "-").replace(".", "-")


def pypi_reachable(timeout: float = 4.0) -> bool:
    """One quick request, so an offline plan says 'not checked' at once instead of waiting on retries per step."""
    if os.environ.get("LOCKSTEP_UV"):  # a stand-in resolver (tests) needs no network
        return True
    try:
        req = urllib.request.Request("https://pypi.org/simple/pip/", method="HEAD",
                                     headers={"User-Agent": "lockstep (upgrade planner)"})
        with urllib.request.urlopen(req, timeout=timeout):
            return True
    except Exception:
        return False


def find_uv() -> str | None:
    if os.environ.get("LOCKSTEP_UV"):
        return os.environ["LOCKSTEP_UV"]
    local = Path(sys.executable).parent / "uv"
    if local.exists():
        return str(local)
    return shutil.which("uv")


# --------------------------------------------------------------------------
# A pin's own metadata, in the shape lockstep/build.py reads
# --------------------------------------------------------------------------

def _fetch_meta(name: str, version: str) -> dict | None:
    path = CACHE / f"{name}-{version}.v2.json"  # v2: with the release date
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        pass
    try:
        req = urllib.request.Request(f"https://pypi.org/pypi/{name}/{version}/json",
                                     headers={"User-Agent": "lockstep (upgrade planner)"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            doc = json.load(resp)
    except Exception:
        return None
    info, files = doc.get("info") or {}, doc.get("urls") or []
    classifiers = info.get("classifiers") or []
    meta = {
        "latest": version,
        "requires_python": info.get("requires_python") or None,
        "requires_dist": [d for d in (info.get("requires_dist") or []) if "extra ==" not in d],
        "python_classifiers": sorted({m.group(1) for c in classifiers if (m := _PY_CLASSIFIER.match(c))}, key=Version),
        "django_classifiers": sorted({m.group(1) for c in classifiers if (m := _DJ_CLASSIFIER.match(c))}, key=Version),
        "wheel_tags": sorted({f["python_version"] for f in _linux_wheels(files)}),
        "abi3": any("abi3" in f["filename"] for f in _linux_wheels(files)),
        "frameworks": sorted({FRAMEWORKS[c.split(" :: ")[1]] for c in classifiers
                              if c.startswith("Framework :: ") and c.split(" :: ")[1] in FRAMEWORKS}),
        "source": f"https://pypi.org/project/{name}/{version}/",
        # when it came out: an open range it declares (SQLAlchemy>=1.0) speaks for the releases that existed then
        "released": min((f.get("upload_time_iso_8601") or "")[:10] for f in files) if files else None,
    }
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(meta))
    except OSError:
        pass
    return meta


def _exact(req: Requirement) -> str | None:
    for s in req.specifier:
        if s.operator in ("==", "===") and "*" not in s.version:
            return s.version
    return None


def _support(meta: dict, product: str, target: dict) -> tuple[str, str]:
    """How a pin outside the catalog stands with a release it will run with: ("ok" | "test" | "silent", text)."""
    if product == "python":
        if not (meta["requires_python"] or meta["python_classifiers"] or meta["wheel_tags"]):
            return "silent", "says nothing about which Python it supports"
        ok, ev = _python_compat(meta, target)
        if ok:
            return "ok", ""
        if ev == "wheel":
            return "test", f"has no Linux wheel for Python {target['cycle']} (it builds from source, if it can)"
        declared = ", ".join(meta["python_classifiers"]) or meta["requires_python"] or "?"
        if _python_undeclared(meta, target):
            return "test", f"declares Python {declared} ({ev}): {target['cycle']} is newer than it says"
        return "test", f"declares Python {declared} ({ev}), not {target['cycle']}"
    hit = _req_compat(meta, product, target)
    if hit is None:
        if product in meta["frameworks"]:
            return "silent", f"is a {product.capitalize()} package that doesn't say which versions it supports"
        return "none", ""
    ok, ev, text = hit
    if ok:
        return "ok", ""
    if product == "django" and _django_undeclared(meta, target):
        return "test", f"declares {text} ({ev}): {target['cycle']} is newer than it says"
    return "test", f"declares {text} ({ev}), not {target['cycle']}"


def _before_break(meta: dict, product: str, title: str, breaks: list[tuple[str, str]], start: str | None,
                  target: dict, depends: bool) -> tuple[str, str] | None:
    """A pin whose support for a release rests on nothing but an open range (SQLAlchemy>=1.0), or on no requirement in
    its PyPI metadata at all though it needs the product (an old sdist, seen by the resolver), says nothing about a
    breaking release that came out after it. flaskbb/flaskbb: SQLAlchemy-Utils 0.36.8 (July 2020, no requirements on
    PyPI; its setup.py says SQLAlchemy>=1.0) fails on SQLAlchemy 1.4 (March 2021: cannot import name _ColumnEntity), and
    the step had no badge. ("test", text) when the step runs it past such a release (start: the version it ran with
    before, None for none), ("silent", text) when it declares nothing but came out after, None when the declared range
    speaks for the target."""
    hit = _req_compat(meta, product, target)
    if hit and hit[1] == "classifier":
        return None  # a classifier naming the release (Django 4.0): a declaration, whatever the date
    spec = _open_spec(meta, product) if hit else None
    if hit and spec is None:
        return None  # a bounded range: the resolver and _support judge it
    if not hit and not depends:
        return None  # it doesn't need the product
    when = meta.get("released")
    said = f"declares {title} {spec}" if spec and spec != "any" else f"declares {title} with no version" if spec \
        else f"declares no requirement on {title} in its PyPI metadata (an old source release), though it needs it"
    for cycle, day in breaks:
        if when and day and day > when and _v(cycle) <= _v(target["cycle"]) and (start is None or _v(cycle) > _v(start)):
            return "test", (f"{said}, and came out in {when[:7]}, before {title} {cycle}, a breaking release: that says "
                            f"nothing about {target['cycle']}")
    return None if hit else ("silent", said)


# --------------------------------------------------------------------------
# The resolver
# --------------------------------------------------------------------------

# Each Python line's newest patch release (check_plan fills it from the graph): uv reads "--python-version 3.8" as
# 3.8.0, so flake8 7.1.2 (Python >= 3.8.1) looked uninstallable on a 3.8 that every image ships as 3.8.20
PY_PATCH: dict[str, str] = {}


def _uv(uv: str, lines: list[str], python: str, lowest: bool = False) -> tuple[int, str, str]:
    from .project import materialize, shown
    python = PY_PATCH.get(python, python)
    lines, where, why = materialize(lines)  # -e . (the project itself): a copy of its code
    if why:
        return 98, "", why
    try:
        res = subprocess.run([uv, "pip", "compile", "-", "--python-version", python, "--python-platform", PLATFORM,
                              "--no-header", "--annotation-style", "line", "--quiet"]
                             + (["--resolution", "lowest-direct"] if lowest else []),
                             input="\n".join(lines) + "\n", capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 99, "", f"could not run uv ({type(exc).__name__})"
    return res.returncode, res.stdout, shown(res.stderr, where)


_BUILD = re.compile(r"Failed to (?:download and )?build `([^`=]+)==")
_SOURCE_BUILD = re.compile(r"Failed to (?:download and |prepare |resolve |fetch )?(?:build|fetch|resolve|download)[^`]*`([^`=@ ]+) @ ")
_NET = re.compile(r"Failed to fetch|error sending request|dns error|Could not connect|timed out|Network unreachable", re.I)
_NOT_FOUND = re.compile(r"Because ([A-Za-z0-9][\w.\-]*) was not found in the package registry")


def not_on_pypi(err: str, lines: list[str]) -> list[str]:
    """The pins uv says aren't on PyPI ("Because sl-pgp was not found in the package registry"): a package the project
    gets from a source of its own (simple-login/app: sl-pgp, from the GitHub releases its [tool.uv] find-links names).
    Only the project's own pins by name, not a URL's: those are installed from where they say."""
    named = {_norm(Requirement(x).name): x for x in lines if not Requirement(x).url}
    return sorted({_norm(m.group(1)) for m in _NOT_FOUND.finditer(err) if _norm(m.group(1)) in named})


def source_kind(url: str) -> str:
    """Where a direct reference installs from, in words: git, Mercurial, Subversion, Bazaar, or a URL."""
    for pre, said in (("git+", "git"), ("git://", "git"), ("hg+", "Mercurial"), ("svn+", "Subversion"), ("bzr+", "Bazaar")):
        if url.startswith(pre):
            return said
    return "a URL"


def _python_floor(err: str) -> str | None:
    """The newest Python a blocked resolution says something needs ("the current Python version (3.9.20) does not
    satisfy Python>=3.10"), or None."""
    floor = re.findall(r"does not satisfy Python>=(\d+\.\d+)", err)
    return max(floor, key=lambda v: tuple(map(int, v.split(".")))) if floor else None


def resolve(uv: str, lines: list[str], python: str, skip: set[str], lowest: bool = False) -> dict:
    """uv pip compile the lines (minus skip), cached on disk by the exact pin set and Python: a pinned set resolves the
    same way until a pin's release is yanked, so a re-run of the same plan is instant."""
    from .project import SOURCE, needs
    # the project's own code (-e .) is part of the input: its source (a GitHub ref) too; a local directory may change
    local = needs(lines)
    key = hashlib.sha256(json.dumps([sorted(lines), PY_PATCH.get(python, python), sorted(skip), PLATFORM]
                                    + (["lowest"] if lowest else []) + ([SOURCE[0]] if local else [])).encode()).hexdigest()[:32]
    path = CACHE.parent / "resolve" / f"{key}.json"
    try:
        res = json.loads(path.read_text())
        if res.get("status") == "blocked" and _NOT_FOUND.search(res.get("detail") or ""):
            raise ValueError("cached before a pin not on PyPI was left out")
        if res.get("status") == "blocked" and "python_floor" not in res and _python_floor(res.get("detail") or ""):
            res["python_floor"] = _python_floor(res["detail"])  # cached before the floor was kept
        return res
    except (OSError, ValueError):
        pass
    res = _resolve(uv, lines, python, skip, lowest)
    if res["status"] in ("ok", "blocked") and not (local and not str(SOURCE[0] or "").startswith("https://")):
        # never cache "couldn't run", nor a project directory's own code, which may change
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(res))
        except OSError:
            pass
    return res


def _resolve(uv: str, lines: list[str], python: str, skip: set[str], lowest: bool = False) -> dict:
    """Packages whose metadata can only come from a build that fails today (an old sdist) are left out and listed;
    anything else that fails is a real conflict."""
    left_out, missing = [], []
    for _ in range(6):
        use = [x for x in lines if _norm(Requirement(x).name) not in skip]
        code, out, err = _uv(uv, use, python, lowest)
        if code == 0:
            resolved, via = {}, {}
            for line in out.splitlines():
                m = re.match(r"^([A-Za-z0-9_.\-]+)==(\S+)(?:\s+# via (.*))?$", line.strip())
                if m:
                    resolved[_norm(m.group(1))] = m.group(2)
                    via[_norm(m.group(1))] = [_norm(v.strip()) for v in (m.group(3) or "").split(",") if v.strip() and v.strip() != "-r -"]
            return {"status": "ok", "resolved": resolved, "via": via, "left_out": left_out,
                    **({"not_on_pypi": missing} if missing else {})}
        b = _BUILD.search(err)
        if b and _norm(b.group(1)) not in skip:
            skip = skip | {_norm(b.group(1))}
            left_out.append(_norm(b.group(1)))
            continue
        gone = [n for n in not_on_pypi(err, use) if n not in skip] if "No solution found" in err else []
        if gone:  # not on PyPI: left out and named, and the rest still resolved
            skip = skip | set(gone)
            left_out += gone
            missing += gone
            continue
        if code == 98:
            return {"status": "unchecked", "detail": err, "here": True, "left_out": left_out}
        src = _SOURCE_BUILD.search(err)
        if src and "No solution found" not in err:
            # a requirement from source (the project itself, a git URL) didn't build or fetch: this machine's run
            tail = [x.strip() for x in err.splitlines() if x.strip() and not x.strip().startswith("hint:")][-2:]
            return {"status": "unchecked", "here": True, "left_out": left_out,
                    "detail": f"{src.group(1)} (from source) didn't build or fetch here: " + " / ".join(tail)[-300:]}
        if code == 99 or (_NET.search(err) and "No solution found" not in err):
            return {"status": "unchecked", "detail": "the resolver couldn't run or reach PyPI", "left_out": left_out}
        cause = " ".join(x.strip() for x in err.splitlines() if x.strip() and not x.strip().startswith("hint:"))
        cause = re.sub(r"^error: No solution found when resolving dependencies:?\s*", "", cause)
        cause = re.sub(r"\s*cause:\s*", " ", cause).strip()
        mentioned = sorted({_norm(Requirement(x).name) for x in use
                            if re.search(rf"(?<![\w-]){re.escape(_norm(Requirement(x).name))}(?![\w-])", _norm(err))})
        # the step's Python is too old for something in the chain (inventree/InvenTree: django-mptt 0.22 needs
        # django-js-asset 4, which needs Python >=3.10): lockstep verify records it and plans again
        floor = _python_floor(err)
        return {"status": "blocked", "detail": cause[:400], "mentioned": mentioned, "left_out": left_out,
                **({"python_floor": floor} if floor else {})}
    return {"status": "unchecked", "detail": "too many packages fail to build", "left_out": left_out}


# --------------------------------------------------------------------------
# A plan, step by step
# --------------------------------------------------------------------------

def check_plan(conn, plan, stack, resolver: bool = True, metadata: bool = True, progress=None) -> dict:
    """Per step: bumps of outside pins, how outside pins stand with what moves, and the resolver's verdict."""
    from .project import PROJECT_URL, use
    use(stack.source)  # the project's own code, for a requirement on it (-e .)
    index = product_index()
    raw_states = [dict(plan.start)]
    for s in plan.steps:
        st = dict(raw_states[-1])
        for a, b in s.moves:
            if a.rsplit("-", 1)[0] != b.rsplit("-", 1)[0]:  # a replacement: the old package goes (django-rest-auth)
                st.pop(a.rsplit("-", 1)[0], None)
            st[b.rsplit("-", 1)[0]] = b
        raw_states.append(st)
    names = sorted({r for st in raw_states for r in st.values()}
                   | {f"{p}-{c.cycle}" for p, c in stack.components.items()})  # set-aside ones too (patch raises)
    rels = {r["name"]: r for r in G.rows(conn, """
        MATCH (r:Release) WHERE r.name IN $names
        RETURN r.name AS name, r.product AS product, r.cycle AS cycle, r.latest AS latest, r.needs AS needs""",
                                           {"names": names})}
    states = [{rels[r]["product"]: r for r in st.values() if r in rels} for st in raw_states]
    PY_PATCH.update({x["cycle"]: x["latest"] for x in G.rows(conn, "MATCH (r:Release {product: 'python'}) "
                                                               "RETURN r.cycle AS cycle, r.latest AS latest")
                     if x["latest"] and x["latest"].count(".") == 2})
    # which releases make a statement about which products (a REQUIRES edge), for components in the graph that
    # plug into what a step moves but say nothing about it (django-crispy-forms 1.7 and Django)
    says = {(r["r"], r["p"]) for r in G.rows(conn, """
        MATCH (r:Release)-[:REQUIRES]->(p:Product) WHERE r.name IN $names RETURN r.name AS r, p.name AS p""",
                                              {"names": names})}
    moved = [sorted(p for p in after if before.get(p) != after[p]) for before, after in zip(states, states[1:])]

    pypi_products = {p for p, v in index.items() if v.get("ecosystem") == "pypi"}
    in_stack = set(stack.components) | set(stack.unknown)
    # development-only requirements are set aside: production deploys don't install them (lockstep/aside.py)
    pins = {n: t for n, t in stack.pins.items() if n not in set(getattr(plan, "dev", []) or [])}
    outside = {n: t for n, t in pins.items() if n not in in_stack}
    out = {"steps": {}, "notes": [], "outside": sorted(outside.values(), key=str.lower)}

    # 1. What releases in the graph require of pins outside it (Django 4.2: sqlparse>=0.3.1): raise them in the
    #    step that needs it, or say they conflict when raising can't help (an upper bound)
    current = {}
    for n, t in outside.items():
        try:
            req = Requirement(t)
        except InvalidRequirement:
            continue
        current[n] = _exact(req) or next((s.version for s in req.specifier if s.operator in (">=", "~=", ">")), None)
    bumps, conflicts = {}, {}
    for i, st in enumerate(states):
        py = rels[st["python"]]["latest"] if st.get("python") in rels else "3.12.0"
        env = {"python_version": ".".join(py.split(".")[:2]), "python_full_version": py, "sys_platform": "linux",
               "platform_system": "Linux", "os_name": "posix", "platform_machine": "x86_64", "implementation_name":
               "cpython", "platform_python_implementation": "CPython", "extra": ""}
        for p, r in sorted(st.items()):
            for need in rels[r].get("needs") or []:
                req = Requirement(need)
                n = _norm(req.name)
                if current.get(n) is None or (req.marker is not None and not req.marker.evaluate(env)):
                    continue
                try:
                    if req.specifier.contains(current[n], prereleases=True):
                        continue
                    lows = [s.version for s in req.specifier if s.operator in (">=", "~=", ">", "==")]
                    raise_ok = bool(lows) and all(Version(lo) > Version(current[n]) for lo in lows)
                except InvalidVersion:
                    continue
                if raise_ok:
                    bumps.setdefault(i, []).append({
                        "package": n, "from": current[n], "to": str(req.specifier), "by": r,
                        "text": f"{n} {current[n]} → {req.specifier}, which {_title(r, rels)} requires"})
                    current[n] = max(lows, key=Version)
                else:
                    conflicts.setdefault(i, []).append(f"{_title(r, rels)} requires {n}{req.specifier}; you pin {n} {current[n]}")
    if bumps.get(0) or conflicts.get(0):
        out["notes"].append("Your own pins already fall short of what the stack requires: " + "; ".join(
            [b["text"] for b in bumps.get(0, [])] + conflicts.get(0, [])))

    # 2. The resolver, on the whole pin set with each step applied
    spec_now = dict(outside)
    # a range that installs a newer release line than the one the plan starts from (tko22/flask-boilerplate: flask>=1.0.2,
    # read at Flask 1.0, while a deploy installs 3.x and verify blamed the Python step): held at that line's newest patch
    # until a step moves it, so verify installs what the plan assumed, and step 1's do: line pins it
    floats = _floating_past(conn, pins, states[0], rels, pypi_products, stack)
    aside = _aside_graph(conn, stack, pins)
    floating = _floating_graph(conn, says, stack, pins, pypi_products)
    step_lines = []
    outside_py: list[str | None] = []  # each state's Python when it's older than the graph (step_lines has None)
    patch_raised: set[str] = set()  # pins raised to their line's newest patch (_stale_patch), once
    removed: set[str] = set()   # replaced or removed by a "remove" step of the plan, from that step on
    removed_at = []
    raised: dict[str, str] = {}  # raised by a step (fixes): {name: version}, from that step on
    for i, st in enumerate(states):
        step = plan.steps[i - 1] if i else None
        if step is not None:
            removed |= set(step.removes)
            # replaced by another package in this step: its own pin goes from here on (not "set aside, as pinned")
            removed |= {a.rsplit("-", 1)[0] for a, b in step.moves if a.rsplit("-", 1)[0] != b.rsplit("-", 1)[0]}
            for n, v in step.raises.items():  # a pin raised so this step installs (fixes, below)
                was = current.get(n) or raised.get(n) or (pins.get(n) or "").split("==")[-1] or "(unpinned)"
                if v is None:
                    bumps.setdefault(i, []).append({"package": n, "from": was, "to": "", "by": "",
                                                    "text": f"drop {n} {was}: it doesn't build on this step's Python, and "
                                                            "the pins that needed it are raised past it (lockstep verify)"})
                    raised[n] = None
                    continue
                kind = getattr(step, "raise_why", {}).get(n)
                found = getattr(step, "raise_found", {}).get(n)
                why = (f"the release you pin doesn't import with this step; lockstep verify installed {v} with it, and "
                       "it imports" if kind == "verify" else
                       f"the release you pin doesn't import with this step (lockstep verify); {found}, which imported with "
                       f"an earlier round's pins, needs newer than this plan moves to, so {v} is the newest release that "
                       "installs with this step's pins: check that it imports (lockstep verify)" if kind == "verify-resolved"
                       else f"the release you pin doesn't install with this step; {v} does: the newest patch of the first "
                            "release line uv finds that installs, which is the patch the graph judges that line by"
                       if kind == "line"
                       else f"the release you pin doesn't install with this step; {v} is the smallest release uv finds that does")
                bumps.setdefault(i, []).append({"package": n, "from": was, "to": f"=={v}", "by": "",
                                                "text": f"{n} {was} → {v}: {why}"})
                current[n] = raised[n] = v
        removed_at.append(set(removed))
        if i:
            _pin_floating(i, st, floating, spec_now, raised, removed, bumps)
        for b in bumps.get(i, []):
            spec_now[b["package"]] = f"{b['package']}{b['to']}"
        lines = {n: x for n, x in spec_now.items() if n not in removed}
        for p, r in st.items():
            if p not in pypi_products or (p in stack.components and stack.components[p].provided_by == "os"):
                continue
            unmoved = states[0].get(p) == r
            lines[p] = pins[p] if unmoved and p in pins and p not in floats else f"{p}=={rels[r]['latest']}"
            if unmoved and p in floats and i == 1 and p not in removed:
                bumps.setdefault(1, []).append({
                    "package": p, "from": floats[p]["from"], "to": f"=={rels[r]['latest']}", "by": r,
                    "text": f"{_title(r, rels)}: {floats[p]['pin']} → {rels[r]['latest']}: the range installs "
                            f"{floats[p]['newest']} today, past {_title(r, rels)}, where this plan starts; pinned until "
                            "a step moves it"})
            # The graph judges a release line by its newest patch (Flask-RESTful 0.3 by 0.3.10). A pin older than that
            # (0.3.7) gets no such claim: once a step moves what it runs with, raise it to the patch the claim rests on
            if unmoved and p in pins and p not in floats and i and p not in raised and _stale_patch(pins[p], rels[r].get("latest")) and \
                    any(states[0].get(q) != st.get(q) for q in (index.get(p, {}).get("requires") or []) + ["python"]):
                lines[p] = f"{p}=={rels[r]['latest']}"
                if p not in patch_raised:
                    patch_raised.add(p)
                    was = _pin_version(pins[p])
                    bumps.setdefault(i, []).append({
                        "package": p, "from": was, "to": f"=={rels[r]['latest']}", "by": r,
                        "text": f"{_title(r, rels)}: {was} → {rels[r]['latest']}, the line's newest patch: the graph judges "
                                f"{_title(r, rels)} by it, and that is what runs with this step; {was} may not"})
        for p in list(stack.unknown) + list(stack.components):
            if p not in st and p in pins and p not in removed:
                lines[p] = pins[p]  # outside the graph, or set aside by the plan: as the project pins it
                r0 = states[0].get(p) or (f"{p}-{stack.components[p].cycle}" if p in stack.components else None)
                # set aside: still judged by its line's newest patch, so raise to it as above
                if r0 in rels and i and p not in raised and _stale_patch(pins[p], rels[r0].get("latest")) and \
                        any(states[0].get(q) != st.get(q) for q in (index.get(p, {}).get("requires") or []) + ["python"]):
                    lines[p] = f"{p}=={rels[r0]['latest']}"
                    if p not in patch_raised:
                        patch_raised.add(p)
                        was = _pin_version(pins[p])
                        bumps.setdefault(i, []).append({
                            "package": p, "from": was, "to": f"=={rels[r0]['latest']}", "by": r0,
                            "text": f"{_title(r0, rels)}: {was} → {rels[r0]['latest']}, the line's newest patch: the graph "
                                    f"judges {_title(r0, rels)} by it; {was} may not run with this step"})
        for n, v in raised.items():
            if v is None:
                lines.pop(n, None)  # dropped (lockstep verify): nothing needs it any more
            elif n not in removed and not (n in st and states[0].get(n) != st.get(n)):
                lines[n] = f"{n}=={v}"  # raised by an earlier step (fixes), unless the plan has moved it since
        if i:
            _aside_breaks(i, st, lines, aside, stack, removed, raised, bumps)
        py = rels[st["python"]]["cycle"] if st.get("python") in rels else None
        step_lines.append((sorted(lines.values(), key=str.lower), py))
        # a Python older than the graph, before the plan moves it in (OpenOversight's 3.5): not for the resolver (uv
        # resolves for 3.6 and later only), but verify says that step's Python, never "the stack has no Python version"
        was = str(raw_states[i].get("python") or "") if i < len(raw_states) else ""
        outside_py.append(was.removeprefix("python-") if not py and was.startswith("python-") else None)
    online = (resolver or metadata) and pypi_reachable()
    uv = find_uv() if resolver else None
    built: list[str] = []  # pins left out of the resolve because their build fails today
    if (resolver or metadata) and not online:
        resolver = metadata = False
        results = [{"status": "unchecked", "detail": "PyPI isn't reachable (offline?), so the pin checks didn't run"}] * len(states)
    elif not resolver:
        results = [{"status": "unchecked", "detail": "resolver check skipped (--no-check)"}] * len(states)
    elif not uv:
        results = [{"status": "unchecked", "detail": "uv not found (pip install uv)"}] * len(states)
    elif not any(lines for lines, _ in step_lines):
        results = [{"status": "unchecked", "detail": "no Python packages"}] * len(states)  # a Node.js app: nothing to resolve
    elif all(py is None for _, py in step_lines):
        results = [{"status": "unchecked", "detail": "the stack has no Python version"}] * len(states)
    else:
        # from the first step with a Python: a stack on an unknown Python (FROM python:3) gets one from the plan's first
        # step, and every step after it is checked (liangliangyy/DjangoBlog: elasticsearch 7.17 against urllib3 2)
        first = next(k for k, (_, py) in enumerate(step_lines) if py)
        base = resolve(uv, *step_lines[first], set())
        skip = set(base.get("left_out", []))
        if base["status"] == "unchecked":  # the resolver can't run at all: don't wait on it once per step
            results = [base] * len(states)
        else:
            done = [0]

            lock_only = {_norm(n) for n in (getattr(stack, "lock_only", []) or [])}

            def one(x):
                if x[1] is None:
                    return {"status": "unchecked", "detail": "the stack has no Python version at this step"}
                r = resolve(uv, x[0], x[1], skip)
                # a pin found only in a lock file (perhaps a stale one) never blocks a step: check again without it,
                # as long as the line is the lock file's own (not one the plan moved or raised)
                stale = {m for m in set(r.get("mentioned", [])) & lock_only
                         if _pin_text(m, x[0]) == pins.get(m)} if r["status"] == "blocked" else set()
                if stale:
                    r = dict(resolve(uv, x[0], x[1], skip | stale))
                    r["left_out"] = sorted(set(r.get("left_out", [])) | stale)
                    r["lock_only_left_out"] = sorted(stale)
                done[0] += 1
                if progress:
                    progress(f"checking each step against your pins: {done[0]} of {len(step_lines) - 1}")
                return r
            with ThreadPoolExecutor(max_workers=8) as pool:
                rest = iter(list(pool.map(one, [x for k, x in enumerate(step_lines) if k != first])))
            results = [base if k == first else next(rest) for k in range(len(step_lines))]
        missing = sorted({n for r in results for n in r.get("not_on_pypi", [])} | set(base.get("not_on_pypi", [])))
        built = sorted(skip - set(missing))  # left out of the resolve: their build fails today
        if built:
            out["notes"].append(_left_out_note(built, []))
        if missing:
            one = len(missing) == 1
            be, it = ("isn't", "it") if one else ("aren't", "them")
            out["notes"].append(f"{', '.join(missing)} {be} on PyPI, where the resolver and verify "
                                f"install from, so both leave {it} out at every step: not checked. A "
                                "package a project installs from git or from a package index of its own (pyproject's "
                                "[tool.uv] find-links, say) isn't on PyPI.")
        stale_all = sorted({n for r in results for n in r.get("lock_only_left_out", [])})
        if stale_all:
            out["notes"].append(f"Pins found only in a lock file ({', '.join(stale_all)}) were left out of the resolver check "
                                "where they alone stood in the way: a lock file that no manifest uses may be stale.")
        if base["status"] == "blocked":
            out["notes"].append(f"The resolver couldn't check your pins as they are: uv finds no solution for them here "
                                f"today ({base['detail']}). Each step is checked for what it changes.")
        elif base.get("here"):
            out["notes"].append(f"The resolver couldn't run here: {base['detail']}.")
    out["fixes"] = _fixes(uv, plan, states, step_lines, results, moved, outside, stack, removed_at, skip, pins, rels, aside) \
        if uv and len(results) == len(states) and results[0]["status"] != "unchecked" else []
    out["start"] = results[0]
    out["start_lines"], out["start_python"] = step_lines[0]
    out["start_python_outside"] = outside_py[0]
    out["states"] = states  # {product: release} before and after each step (lockstep verify)

    # 3. Every pin a step installs against what the step moves: pins outside the graph by their own metadata, at the
    #    version installed there (the project's pin, a raise by this or an earlier step, or what uv resolved), and
    #    components the plan set aside by their graph edges. babybuddy/babybuddy: easy-thumbnails, raised to 2.8.1 at
    #    step 6 (Django <= 4.0), and django-import-export 2.4, set aside (Django <= 3.1), broke the Django 4.1 step,
    #    which had no badge because neither was checked after the plan raised or set it aside.
    resolved0 = results[0].get("resolved", {})
    versions = {}
    for n, t in outside.items():
        try:
            v = _exact(Requirement(t)) or resolved0.get(n)
        except InvalidRequirement:
            v = None
        if v:
            versions[n] = v
    # set aside or older than the graph covers, at a release line the graph doesn't have: judged by metadata too
    aside_lines = (aside or {}).get("lines", {})
    loose = {p for p in set(stack.components) | set(stack.unknown)
             if p in pins and p != "python" and p not in states[0] and index.get(p, {}).get("ecosystem") == "pypi"
             and _line_of(aside_lines.get(p, []), _pin_version(pins[p])) is None}

    def installed(i: int, n: str) -> str | None:
        return next((x for x in step_lines[i][0] if _req_name(x) == n), None)

    def ver_at(i: int, n: str) -> str | None:
        line = installed(i, n)
        if line is None or n in removed_at[i]:
            return None
        return _pin_version(line) or results[i].get("resolved", {}).get(n) or \
            (versions.get(n) if line == outside.get(n) else None)
    # installed from source: the project itself (-e .) is the app, which verify starts; a git or archive URL has no PyPI
    # metadata, so it is named as not checked wherever a step moves something it requires (the resolver still holds it
    # to what it declares)
    from_source = {n for n, t in outside.items() if _from_source(t)}
    sourced = {n: t.split(" @ ", 1)[-1] for n, t in outside.items() if n in from_source and PROJECT_URL not in t}
    meta_names = sorted((set(outside) - from_source) | loose)
    vers = [{n: ver_at(i, n) for n in meta_names} for i in range(len(states))]
    wanted = sorted({(n, v) for row in vers for n, v in row.items() if v})
    metas = {}
    if metadata and wanted:
        with ThreadPoolExecutor(max_workers=16) as pool:
            metas = dict(zip(wanted, pool.map(lambda nv: _fetch_meta(*nv), wanted)))
    raised_at: dict[str, int] = {}
    # breaking releases (data/curated/breaking.yml), by product: (cycle, first released)
    breaks: dict[str, list[tuple[str, str]]] = {}
    node_patch = node_patches()
    npm_facts = node_facts()
    for x in G.rows(conn, "MATCH (r:Release) WHERE r.breaking IS NOT NULL RETURN r.product AS p, r.cycle AS c, "
                          "r.released AS d ORDER BY d"):
        breaks.setdefault(x["p"], []).append((x["c"], str(x["d"]) if x["d"] else None))
    for i, s in enumerate(plan.steps, 1):
        st, r = states[i], results[i]
        via = r.get("via") or results[0].get("via") or {}
        test, silent = [], []
        changed = {n for n in meta_names if vers[i][n] and vers[i][n] != vers[i - 1][n] and vers[i - 1][n]}
        raised_at.update({n: s.n for n in changed})

        def pin_of(n: str) -> str:
            v = vers[i][n]
            if v is None:
                return f"{n} (unpinned)"
            return f"{n} {v}" + (f" (raised at step {raised_at[n]})" if n in raised_at else
                                 " (set aside)" if n in loose and n in stack.components else "")
        for p in sorted(set(moved[i - 1]) | ({q for q in st if q in pypi_products or q == "python"} if changed else set())):
            target = {"cycle": rels[st[p]]["cycle"], "latest": rels[st[p]]["latest"]}
            for n in meta_names:
                if n in removed_at[i] or n == p or (n in loose and n in st):
                    continue
                if p not in moved[i - 1] and n not in changed:
                    continue  # a pin this step raises runs with everything here for the first time; the rest, with what moved
                v = vers[i][n]
                if v is None and installed(i, n) is not None and installed(i, n) != outside.get(n):
                    continue  # raised to a range and the resolver didn't run: the version isn't known
                if v is None and installed(i, n) is None:
                    continue
                pin = pin_of(n)
                meta = metas.get((n, v)) if v else None
                if meta is None:
                    if p in moved[i - 1] and (p == "python" or n in via.get(p, [])):
                        silent.append(f"{pin}: its metadata couldn't be read")
                    continue
                verdict, text = _support(meta, p, target)
                if verdict in ("ok", "none") and p != "python":
                    # what this pin already ran with: p before this step (it is flagged at the step that crosses
                    # the break, not again at each one after), or nothing when the step raises the pin itself
                    start = rels[states[i - 1][p]]["cycle"] if n not in changed and states[i - 1].get(p) in rels \
                        else None
                    early = _before_break(meta, p, index.get(p, {}).get("title") or p, breaks.get(p, []), start, target,
                                          n in via.get(p, []))
                    if early:
                        verdict, text = early
                if verdict == "test":
                    test.append({"pin": pin, "product": p, "text": f"{pin} {text}", "source": meta["source"]})
                elif verdict == "silent" and p in moved[i - 1]:
                    silent.append(f"{pin} {text}")
            for n in sorted(sourced) if p in moved[i - 1] else []:
                if n not in removed_at[i] and n in via.get(p, []):
                    silent.append(f"{n}: installed from {source_kind(sourced[n])}; not checked against "
                                  f"{_title(st[p], rels)} (no PyPI metadata to read; the resolver holds it to what it "
                                  "declares)")
            # components in the graph that plug into p (the catalog says they constrain it) but whose release here
            # declares nothing about it: no edge to check, so say so
            for q, rq in sorted(st.items()) if p in moved[i - 1] else []:
                if q != p and p in (index.get(q, {}).get("requires") or []) and (rq, p) not in says \
                        and p in ("python", "django", "flask", "wagtail"):
                    silent.append(f"{_title(rq, rels)} says nothing about which {index[p]['title']} versions it supports")
        test += _aside_tests(i, st, states[i - 1], step_lines, aside, removed_at[i], stack,
                             set(getattr(plan, "dev", []) or []))
        test += _lock_file_tests(npm_facts, list(getattr(stack, "npm_locked", []) or []), states[i - 1], st, rels)
        status, detail, conflict = r["status"], r.get("detail", ""), []
        if status == "ok" and not bumps.get(i) and not any(p in pypi_products or p == "python" for p in moved[i - 1]):
            # an npm, database or OS step: the Python pins are the ones the step before resolved
            npm = any(index.get(p, {}).get("ecosystem") == "npm" for p in moved[i - 1])
            status, detail = "skipped", ("this step changes no Python package, so uv has nothing new to resolve"
                                         + ("; the npm packages' peer ranges aren't checked" if npm else ""))
        if status == "blocked":
            mine = set(moved[i - 1]) | {b["package"] for b in bumps.get(i, [])}
            conflict = [m for m in r.get("mentioned", []) if m not in mine] or r.get("mentioned", [])
            if results[0]["status"] == "blocked" and not set(r.get("mentioned", [])) & mine:
                status, detail, conflict = "unchecked", "uv finds no solution for your pins as they are either (see the notes)", []
        prev = {_req_name(x): x for x in step_lines[i - 1][0]}
        if i == 1:  # against the file as written: a floating range is pinned at step 1
            prev.update({n: pins[n] for n in floats if n in prev})
        now = {_req_name(x): x for x in step_lines[i][0]}
        npm_raise = _node_patch_raises(node_patch, states[i - 1], st, rels)
        out["steps"][s.n] = {
            "lines": step_lines[i][0], "python": step_lines[i][1],  # the whole pin set after the step (lockstep verify)
            "python_outside": outside_py[i],
            # the requirement lines this step changes, to paste into the project's pin file
            "edits": [x for n, x in now.items() if prev.get(n) != x] + [f"remove {n}" for n in prev if n not in now]
                     # npm packages a step moves, as package.json takes them
                     + [f"{p}@{rels[st[p]]['latest']}" for p in moved[i - 1]
                        if index.get(p, {}).get("ecosystem") == "npm" and rels.get(st[p], {}).get("latest")]
                     # a late patch the newer Node.js needs (webpack 4.47.0 past Node.js 16), when the line stays
                     + [f"{b['package']}{b['to']}" for b in npm_raise],
            "bumps": bumps.get(i, []) + npm_raise,
            "conflicts": conflicts.get(i, []),
            "outside_test": test,
            "unchecked": silent,
            "resolver": {"status": status, "detail": detail, "left_out": r.get("left_out", []),
                         "conflict": [_conflict_text(_pin_text(c, step_lines[i][0])) for c in conflict],
                         # for lockstep verify: what this step moved that uv names, under a Python floor
                         **({"python_floor": r["python_floor"],
                             "moved_named": sorted(set(moved[i - 1]) & set(r.get("mentioned", [])))}
                            if status == "blocked" and r.get("python_floor") else {})},
        }
    if built and resolver and uv:
        # left out as a pin, but another pin still brings it in (pythonindia/junction: anyjson 0.3.3, which Celery 3.1.20
        # needs through kombu): the steps that keep that pin are BLOCKED on it, which "left out at every step" hid
        via = sorted({c for s in out["steps"].values() if s["resolver"]["status"] == "blocked"
                      and any(re.search(rf"build `{re.escape(n)}==", s["resolver"]["detail"] or "", re.I) for n in built)
                      for c in s["resolver"]["conflict"] if _req_name(c.split(" (")[0]) not in built})
        if via:
            out["notes"] = [_left_out_note(built, via) if n == _left_out_note(built, []) else n for n in out["notes"]]
    return out


def _floating_past(conn, pins: dict, start: dict, rels: dict, pypi_products: set, stack) -> dict:
    """{product: {pin, from, newest}} for the components in the graph whose pin, a range or no version at all, allows a
    newer release line than the one the plan starts from: what pip installs today isn't what the plan assumed. A range
    with an upper bound is read at the newest line it allows (bakerydemo's django<3.2,>=3.1), so it doesn't float."""
    cands = {}
    for p, r in start.items():
        if p not in pins or p not in pypi_products or r not in rels or \
                (p in stack.components and stack.components[p].provided_by == "os"):
            continue
        try:
            req = Requirement(pins[p])
        except InvalidRequirement:
            continue
        if req.url or _exact(req):
            continue
        cands[p] = (req, r)
    if not cands:
        return {}
    newer: dict[str, list] = {}
    for x in G.rows(conn, "MATCH (x:Release) WHERE x.product IN $ps RETURN x.product AS p, x.cycle AS c, x.latest AS l",
                    {"ps": sorted(cands)}):
        newer.setdefault(x["p"], []).append((x["c"], x["l"]))
    out = {}
    for p, (req, r) in cands.items():
        try:
            line = Version(rels[r]["cycle"])
            past = [l for c, l in newer.get(p, []) if l and Version(c) > line and req.specifier.contains(l)]
        except InvalidVersion:
            continue
        if past:
            low = next((s.version for s in req.specifier if s.operator in (">=", "~=", ">")), "")
            out[p] = {"pin": str(req.specifier) or "(no version)", "from": low,
                      "newest": f"{_title(r, rels).rsplit(' ', 1)[0]} {max(past, key=Version)}"}
    return out


def _left_out_note(built: list[str], via: list[str]) -> str:
    one = len(via) == 1
    return (f"uv can't read {', '.join(built)}'s requirements without building it from source, and that build fails "
            "today (an old source release), so "
            + ("the resolver leaves it out at every step" if not via else
               f"it is left out of the resolve, but {', '.join(via)} need{'s' if one else ''} it, so the steps with "
               f"{'that pin' if one else 'those pins'} are BLOCKED")
            + "; pip install would fail on it too.")


def node_patches() -> dict[str, dict]:
    """npm release lines whose support for newer Node.js came in a late patch (data/curated/webpack.yml's node_patch:
    webpack 4.47.0 runs on Node.js 18+, earlier 4.x patches don't), by release name."""
    import yaml
    out = {}
    for path in sorted(CURATED_DIR.glob("*.yml")):
        doc = yaml.safe_load(path.read_text()) or {}
        for cycle, fact in (doc.get("node_patch") or {}).items() if isinstance(doc, dict) else ():
            out[f"{doc['product']}-{cycle}"] = fact
    return out


def node_facts() -> dict[str, dict]:
    """The curated Node.js matrices of npm packages (data/curated: webpack, react-scripts, node-sass), by product."""
    import yaml
    index = product_index()
    out = {}
    for path in sorted(CURATED_DIR.glob("*.yml")):
        doc = yaml.safe_load(path.read_text()) or {}
        if isinstance(doc, dict) and doc.get("compat") and index.get(doc.get("product"), {}).get("ecosystem") == "npm":
            out[doc["product"]] = doc
    return out


def _runs_text(cycles) -> str:
    """Node.js majors as runs: "8–16 and 18–26"."""
    nums = sorted({int(c) for c in cycles})
    runs, start = [], None
    for i, n in enumerate(nums):
        start = n if start is None else start
        if i + 1 == len(nums) or nums[i + 1] != n + 1:
            runs.append(str(start) if start == n else f"{start}–{n}")
            start = None
    return " and ".join(runs)


def _lock_file_tests(facts: dict, locked: list[str], before: dict, after: dict, rels: dict) -> list[dict]:
    """A Node.js step that a curated break of a package only the lock file pins falls on (webpack 4.41.3 under
    @vue/cli-service 4, Node.js 14 -> 24): TEST, with the fact and what to update. Only breaks this step brings: on
    the Node.js the stack ran before, the package ran."""
    old, new = before.get("nodejs"), after.get("nodejs")
    if not old or not new or old == new or old not in rels or new not in rels:
        return []
    was, now = rels[old]["cycle"], rels[new]["cycle"]
    index = product_index()
    out = []
    for item in locked:
        name, _, version = item.rpartition("@")
        doc = facts.get(name)
        try:
            v = Version(version)
        except InvalidVersion:
            continue
        if not doc:
            continue
        line = str(v.major) if index[name]["cycle"] == "major" else f"{v.major}.{v.minor}"
        ok = [str(c) for c in (doc.get("compat") or {}).get(line, [])]
        patch = (doc.get("node_patch") or {}).get(line)
        if patch and v < Version(str(patch["version"])):  # before the patch that added newer Node.js (webpack 4.47.0)
            ok = [c for c in ok if int(c) <= int(patch["above_node"])]
        if not ok or now in ok or was not in ok:
            continue
        title = index[name]["title"]
        why = (f"{patch['note']} ({patch['source']})" if patch and v < Version(str(patch["version"]))
               else f"{title} {line} runs on Node.js {_runs_text(ok)} ({doc['source']})")
        out.append({"text": f"{name} {version}, which only your lock file pins (an indirect dependency): {why}. Update it "
                            f"in the lock file, or the package that pulls it in, before Node.js {now}, and test the "
                            "build (lock file)", "package": name, "lock": True})
    return out


def _node_patch_raises(node_patch: dict, before: dict, after: dict, rels: dict) -> list[dict]:
    """The step that moves Node.js past an npm line's older patches (webpack 4 past Node.js 16) installs the patch the
    graph judges that line by (4.47.0), when the step keeps the line: the plan's own claim rests on it."""
    old, new = before.get("nodejs"), after.get("nodejs")
    if not old or not new or old == new or old not in rels or new not in rels:
        return []
    out = []
    for p, r in sorted(after.items()):
        fact = node_patch.get(r)
        if not fact or before.get(p) != r:
            continue
        ceiling = Version(str(fact["above_node"]))
        if Version(rels[old]["cycle"]) <= ceiling < Version(rels[new]["cycle"]):
            out.append({"package": p, "from": rels[r]["cycle"], "to": f"@{fact['version']}", "by": r,
                        "text": f"{p} {rels[r]['cycle']} → {fact['version']}, for Node.js {rels[new]['cycle']}: "
                                f"{fact['note']} ({fact['source']})"})
    return out


def _fixes(uv, plan, states, step_lines, results, moved, outside, stack, removed_at, skip, pins=None, rels=None,
           aside=None) -> list[dict]:
    """The first step uv can't install because of a pin outside the graph (or set aside by the plan) that a raise or a
    removal fixes (a step nothing fixes stays BLOCKED, and the next blocked step is looked at): does some release of it
    install with the step? Then raise it in that step. Does none? Then one step before it replaces
    or removes the package, and the rest of the plan is checked without it (api.checked_plan applies these and checks
    again). The start isn't fixed here: pins that don't resolve today are the project's to sort out first."""
    if results[0]["status"] == "blocked":
        return []
    graph_side = set(stack.components)
    # pins outside the graph that block an earlier step and nothing fixes: left out of the later steps' search, which
    # they would block too and hide what else blocks them (jaesivsm/JARR: the-conf 0.0.17 on Python 3.12, steps 11-12)
    stuck: set[str] = set()
    for i in range(1, len(states)):
        r = results[i]
        if r["status"] != "blocked":
            continue
        lines, py = step_lines[i]
        lines = [x for x in lines if _req_name(x) not in stuck]
        # and what this step's own check left out (a pin that doesn't build here: jaesivsm/JARR's kombu on Python 3.12),
        # else every resolve below fails on it, not on the conflict being fixed
        here = set(skip) | set(r.get("left_out") or [])
        pins, rels = pins or {}, rels or {}
        # outside the graph, set aside by the plan, or a component the plan keeps whose line is still the project's own
        # pin (click==7.1.1 under a Flask 2.0.3 that needs click>=7.1.2: a patch raise inside the same release line)
        same_line = lambda m: m in states[i] and pins.get(m) and _pin_text(m, lines) == pins.get(m)
        # a set-aside component this step raises (Flask-SQLAlchemy 3.0.5 for Flask 3.1) may need a component the plan
        # keeps off its line (SQLAlchemy >=1.4.18): raise that too, in the same step
        cross = bool((aside or {}).get("raised_at", {}).get(i, set()) & set(r.get("mentioned", [])))
        eligible = lambda m: m not in moved[i - 1] and m not in removed_at[i] and not _from_source(_pin_text(m, lines)) \
            and (m in outside or (m in graph_side and m not in states[i]) or same_line(m))
        def raise_to(c: str, cur: list[str], res: dict) -> list[dict] | None:
            """c resolved with the step once unpinned: raise it to the smallest release that installs."""
            pin = _pin_text(c, lines)
            low = resolve(uv, [x for x in cur if _req_name(x) != c] + [f"{c}>{_pin_version(pin)}" if _pin_version(pin) else c],
                          py, here, lowest=True)
            ver = (low.get("resolved", {}).get(c) if low["status"] == "ok" else None) or res["resolved"][c]
            if not _higher(ver, _pin_version(pin)):
                return None  # never lower a pin (pylint 2.3.1 -> 2.3.0 only because 2.3.0 lacks the isort<5 bound)
            if same_line(c) and not cross and resolve_cycle(c, ver) != rels.get(states[i][c], {}).get("cycle"):
                return None  # it would leave the release line the plan keeps it on
            # a component set aside is in the graph, which judges its line by the newest patch: raise to that patch
            # when it installs too (SQLAlchemy 1.4.54, not 1.4.0, which Flask-SQLAlchemy 3.0's >=1.4.18 rules out)
            line = _line_of((aside or {}).get("lines", {}).get(c, []), ver)  # set aside, or kept and raised (cross)
            why = None
            if line and line.get("latest") and _higher(line["latest"], ver):
                top = resolve(uv, [x for x in cur if _req_name(x) != c] + [f"{c}=={line['latest']}"], py, here)
                if top["status"] == "ok":
                    ver, why = line["latest"], "line"
            return [{"n": plan.steps[i - 1].n, "package": c, "action": "raise", "version": ver, "pin": pin, "why": why}]

        # First each blocker alone, the pins this step didn't change first: Netflix/security_monkey's step raises
        # marshmallow to 3, and its swag-client 0.4.7 (marshmallow<3) is the pin to raise (3.0.0 resolves), not to remove
        prev_lines = step_lines[i - 1][0]
        alone = sorted((m for m in r.get("mentioned", []) if eligible(m)),
                       key=lambda m: _pin_text(m, lines) != _pin_text(m, prev_lines))
        for c in alone:
            cur = [x for x in lines if _req_name(x) != c] + [c]
            res = resolve(uv, cur, py, here)
            if res["status"] == "ok" and c in res.get("resolved", {}):
                fix = raise_to(c, cur, res)
                if fix:
                    return fix
        # Then unpin the blockers one after another (starlette, then aiosql) until uv resolves or none is left
        loose_names, cur, res = [], list(lines), r
        for _ in range(5):
            cands = [m for m in res.get("mentioned", []) if eligible(m) and m not in loose_names]
            if res["status"] != "blocked" or not cands:
                break
            c = cands[0]
            loose_names.append(c)
            cur = [x for x in cur if _req_name(x) != c] + [c]
            res = resolve(uv, cur, py, here)
        if not loose_names:
            stuck |= {m for m in r.get("mentioned", []) if m in outside}
            continue
        c = loose_names[0]
        pin = _pin_text(c, lines)
        if res["status"] == "ok" and c in res.get("resolved", {}):
            fix = raise_to(c, cur, res)
            if fix:
                return fix
            if c not in outside or not _pin_version(pin) or _higher(res["resolved"][c], _pin_version(pin)):
                stuck |= {m for m in set(r.get("mentioned", [])) | set(loose_names) if m in outside}
                continue  # this step stays BLOCKED, and says so; a later one may still be fixable
            # only an older release installs (postmanlabs/httpbin: meinheld 0.5 has no greenlet cap; 0.6.1 and every
            # release after it need greenlet <0.5, which the step's Python 3.12 moves past). A pin is never lowered:
            # no release above it allows the step, so it is replaced or removed, as when none does
            res = resolve(uv, [x for x in cur if _req_name(x) != c] + [f"{c}>{_pin_version(pin)}"], py, here)
            if res["status"] != "blocked":
                stuck |= {m for m in set(r.get("mentioned", [])) | set(loose_names) if m in outside}
                continue
        # no release allows the step, or only one whose old source release doesn't build today
        if (res["status"] == "blocked" and c in res.get("mentioned", [])) or c in res.get("left_out", []):
            m = re.search(rf"{re.escape(pin)} depends on ([^\s,]+(?:,[<>=!~][^\s,]+)*)", r["detail"]) or \
                re.search(rf"{re.escape(c)}\S* depends on ([^\s,]+(?:,[<>=!~][^\s,]+)*)", res.get("detail", ""), re.I)
            return [{"n": plan.steps[i - 1].n, "package": c, "action": "remove", "pin": pin,
                     "needs": m.group(1) if m else "", "detail": res.get("detail") or r["detail"]}]
        stuck |= {m for m in set(r.get("mentioned", [])) | set(loose_names) if m in outside}
        # nothing fixes this step: go on. jaesivsm/JARR: step 11 stays BLOCKED by the-conf 0.0.17 on Python 3.12, and
        # step 12's own block, the set-aside Flask-SQLAlchemy 3.0.5 it raises for Flask 3.1 against the set-aside
        # SQLAlchemy 1.3.15 (>=1.4.18), was never looked at: raising SQLAlchemy there is a fix of its own
    return []


def _floating_graph(conn, says: set, stack, pins: dict, pypi_products: set) -> dict:
    """Products in the graph that the stack's releases require but the project doesn't pin to a version (Werkzeug under
    a Flask it pins, or capped by lockstep verify), and what their own releases require in turn (Jinja2 2.11: MarkupSafe):
    their release lines, and which releases declare them (COMPATIBLE_WITH), allow them, or fail with them (FAILS_WITH)."""
    eligible = lambda q: q in pypi_products and q not in stack.components and q != "python" and \
        not _pin_version(pins.get(q) or "")
    pairs = {(r, q) for r, q in says if eligible(q)}
    qs, frontier = {q for _, q in pairs}, {q for _, q in pairs}
    for _ in range(2):  # two levels: Flask 1.1 -> Jinja2 2.11 -> MarkupSafe 2.0
        if not frontier:
            break
        rows = [x for x in G.rows(conn, "MATCH (r:Release)-[:REQUIRES]->(p:Product) WHERE r.product IN $f "
                                        "RETURN r.name AS r, p.name AS p", {"f": sorted(frontier)}) if eligible(x["p"])]
        pairs |= {(x["r"], x["p"]) for x in rows}
        frontier = {x["p"] for x in rows} - qs
        qs |= frontier
    if not qs:
        return {}
    qs, rs = sorted(qs), sorted({r for r, _ in pairs})
    lines = {}
    for r in G.rows(conn, "MATCH (r:Release) WHERE r.product IN $q RETURN r.name AS name, r.product AS product, "
                          "r.cycle AS cycle, r.latest AS latest", {"q": qs}):
        if r["latest"]:
            lines.setdefault(r["product"], []).append(r)
    for q in lines:
        lines[q].sort(key=lambda r: _v(r["cycle"]))
    edges = {rel: {(r["a"], r["b"]) for r in G.rows(conn, f"MATCH (a:Release)-[:{rel}]->(b:Release) WHERE a.name IN $r "
                                                         "AND b.product IN $q RETURN a.name AS a, b.name AS b",
                                                    {"r": rs, "q": qs})} for rel in ("COMPATIBLE_WITH", "UNDECLARED")}
    fails = {(r["a"], r["b"]): r["error"] or "" for r in G.rows(
        conn, "MATCH (a:Release)-[f:FAILS_WITH]->(b:Release) WHERE a.name IN $r AND b.product IN $q "
              "RETURN a.name AS a, b.name AS b, f.error AS error", {"r": rs, "q": qs})}
    # what a release's requirements let pip install: declared, undeclared (allowed, never named), or failing (allowed,
    # and an import check found it broken); a line with none of these, its requirements rule out
    allows = edges["COMPATIBLE_WITH"] | edges["UNDECLARED"] | set(fails)
    # the oldest Python each of their lines runs on, so a pin never lands on a line pip won't install on the step's
    # Python (SQLAlchemy 2.1 needs 3.11: testdrivenio/flask-on-docker's Flask-SQLAlchemy 3.1 step is still on 3.8). Only
    # the floor: the newest Python a line has wheels for isn't pip's limit (MarkupSafe 2.0 installs on 3.12 from source)
    py_low = {}
    for r in G.rows(conn, "MATCH (a:Release)-[q:REQUIRES]->(:Product {name: 'python'}) WHERE a.product IN $q "
                          "RETURN a.name AS a, q.spec AS spec", {"q": qs}):
        m = re.search(r"(\d+\.\d+)", r["spec"] or "")
        if m:
            py_low[r["a"]] = m.group(1)
    breaks: dict[str, list[tuple[str, str]]] = {}  # curated breaking releases (data/curated/breaking.yml): (cycle, note)
    for x in G.rows(conn, "MATCH (r:Release) WHERE r.product IN $q AND r.breaking IS NOT NULL RETURN r.product AS p, "
                          "r.cycle AS c, r.breaking AS note", {"q": qs}):
        breaks.setdefault(x["p"], []).append((x["c"], x["note"] or ""))
    return {"lines": lines, "says": pairs, "compat": edges["COMPATIBLE_WITH"], "allows": allows, "fails": fails,
            "breaks": breaks, "py_low": py_low}


def _pin_floating(i: int, st: dict, floating: dict, spec_now: dict, raised: dict, removed: set, bumps: dict) -> None:
    """A product the project leaves floating resolves to the newest release its requirers allow, which the graph may
    know fails with one of them: alerta/alerta's Flask 2.0 step left Werkzeug unpinned, pip installed 3.0.6, and
    `import flask` failed (url_quote, FAILS_WITH). Pin it, in this step, to the newest line every release here requiring
    it declares; a cap that rules those out (werkzeug<2.0, found for the Flask 1.1 the stack starts on) is replaced the
    same way. What a pinned one requires is checked the same way (Jinja2 2.11 and MarkupSafe 2.1). A line that is only
    newer than its requirers declare is left to pip: there's no evidence it breaks, and a pin could block the step."""
    if not floating:
        return
    index = product_index()
    title = lambda q: index.get(q, {}).get("title", q)
    for _ in range(3):
        present = set(st.values())
        for q, qlines in floating["lines"].items():  # pinned to a version: its line requires things too
            hit = _line_of(qlines, _pin_version(spec_now.get(q) or ""))
            if hit and q not in removed:
                present.add(hit["name"])
        added = False
        py = (st.get("python") or "").rsplit("-", 1)[-1]
        low = floating.get("py_low", {})
        runs = lambda x: not py or x["name"] not in low or _v(low[x["name"]]) <= _v(py)
        for q, all_lines in sorted(floating["lines"].items()):
            if q in raised or q in removed:
                continue
            qlines = [x for x in all_lines if runs(x)]  # lines this step's Python runs
            need = sorted(r for r in present if (r, q) in floating["says"])
            if not need:
                continue
            ok = [x for x in qlines if all((r, x["name"]) in floating["compat"] for r in need)]
            now = spec_now.get(q) or ""
            try:
                spec = Requirement(now).specifier if now else SpecifierSet()
            except InvalidRequirement:
                continue
            gets = [x for x in qlines if spec.contains(x["latest"], prereleases=True)
                    and all((r, x["name"]) in floating["allows"] for r in need)]  # what pip can install with all of them
            # what pip installs reads the requirers' PyPI metadata, not the graph's curated limits (Jinja2 2.11's
            # MarkupSafe>=0.23, which the graph keeps below 2.1): at most the newest line your own spec allows
            pip_top = next((x for x in reversed(qlines) if spec.contains(x["latest"], prereleases=True)), None)
            cap = _below_break(q, need, qlines, gets, floating, title, pip_top)
            if cap is None and (not ok or (gets and gets[-1] in ok)):
                continue  # what pip installs runs with all of them (or no line does: the resolver and verify say so)
            failing = None
            to = ok[-1] if ok else None
            if cap is not None:
                to, failing = cap
            elif gets:
                bad = gets[-1]
                failing = next((f"{title(r.rsplit('-', 1)[0])} {r.rsplit('-', 1)[1]} fails with it "
                                f"({floating['fails'][(r, bad['name'])][:120]})"
                                for r in need if (r, bad["name"]) in floating["fails"]), None)
                if failing is None:
                    continue  # only undeclared (newer than they say): no evidence it breaks, and a pin could block
            was = _pin_version(now) or (now[len(q):] if now else "(unpinned)")
            who = ", ".join(f"{title(r.rsplit('-', 1)[0])} {r.rsplit('-', 1)[1]}" for r in need)
            rng = (f"{ok[0]['cycle']}–{ok[-1]['cycle']}" if len(ok) > 1 else ok[0]["cycle"]) if ok else None
            installs = (pip_top if cap is not None else gets[-1]) if gets else None
            why = (f"left {'unpinned' if not now else 'as ' + now}, pip installs {title(q)} {installs['latest']}, and "
                   f"{failing}" if installs else f"{now} rules every one of those out")
            said = (f"{who} run{'s' if len(need) == 1 else ''} with {title(q)} {rng} (the graph)" if rng else
                    f"{who} declare no {title(q)} line together (the graph)")
            bumps.setdefault(i, []).append({
                "package": q, "from": was, "to": f"=={to['latest']}", "by": need[0],
                "text": f"{q}{'' if was[:1] in '<>=!~' else ' '}{was} → {to['latest']}: {said}; {why}"})
            spec_now[q] = f"{q}=={to['latest']}"
            added = True
        if not added:
            break


def _below_break(q: str, need: list[str], qlines: list[dict], gets: list[dict], floating: dict, title,
                 pip_top: dict | None) -> tuple | None:
    """A curated breaking release of a floating product (data/curated/breaking.yml) past the newest line one of its
    requirers here declares, up to the line pip installs: that requirer was written before it (spiral-project/ihatemoney:
    Jinja2 2.11 declares MarkupSafe up to 1.1, pip installs 3.0, past 2.1, which removed the soft_unicode Jinja2 2.11
    imports; Flask-SQLAlchemy 2.4 and SQLAlchemy 1.4). (the newest line pip can install below it, why), or None."""
    if not gets or not pip_top:
        return None
    crossed = []
    for r in need:
        decl = [x for x in qlines if (r, x["name"]) in floating["compat"]]
        if decl:
            crossed += [(c, note, r) for c, note in floating.get("breaks", {}).get(q, [])
                        if _v(decl[-1]["cycle"]) < _v(c) <= _v(pip_top["cycle"])]
    if not crossed:
        return None
    c, note, r = min(crossed, key=lambda x: _v(x[0]))
    below = [x for x in gets if _v(x["cycle"]) < _v(c)]
    if not below:
        return None
    return below[-1], (f"{title(q)} {c} is a breaking release that {title(r.rsplit('-', 1)[0])} {r.rsplit('-', 1)[1]} "
                       f"predates ({note.split('. ')[0][:110]}): capped below it")


def _aside_graph(conn, stack, pins: dict) -> dict:
    """For components the plan may set aside (planned separately, kept as pinned): their release lines, and what each
    line requires and runs with, so a step that breaks one can raise it (_aside_breaks)."""
    names = sorted(p for p in stack.components if p != "python")  # pinned or not: set aside, it stays as it is
    if not names:
        return {}
    lines = {}
    for r in G.rows(conn, "MATCH (r:Release) WHERE r.product IN $p RETURN r.name AS name, r.product AS product, "
                          "r.cycle AS cycle, r.latest AS latest", {"p": names}):
        lines.setdefault(r["product"], []).append(r)
    req, evidence = {}, {}
    for r in G.rows(conn, "MATCH (r:Release)-[q:REQUIRES]->(p:Product) WHERE r.product IN $p "
                          "RETURN r.name AS r, p.name AS p, q.spec AS spec, q.evidence AS ev, q.source AS source",
                    {"p": names}):
        req.setdefault(r["r"], {})[r["p"]] = r["spec"]
        evidence[(r["r"], r["p"])] = (r["ev"] or "", r["source"] or "")
    edges = {}
    for rel in ("COMPATIBLE_WITH", "UNDECLARED"):
        edges[rel] = {(r["a"], r["b"]) for r in G.rows(conn, f"MATCH (a:Release)-[:{rel}]->(b:Release) WHERE a.product IN $p "
                                                              "RETURN a.name AS a, b.name AS b", {"p": names})}
    fails = {(r["a"], r["b"]): r["error"] or "" for r in G.rows(
        conn, "MATCH (a:Release)-[f:FAILS_WITH]->(b:Release) WHERE a.product IN $p OR b.product IN $p "
              "RETURN a.name AS a, b.name AS b, f.error AS error", {"p": names})}
    every = {}  # every product's lines, for the versions a step pins outside the plan (raised SQLAlchemy 1.4.0)
    for r in G.rows(conn, "MATCH (r:Release) WHERE r.product IN $p RETURN r.name AS name, r.product AS product, "
                          "r.cycle AS cycle", {"p": sorted({q for d in req.values() for q in d} | set(names))}):
        every.setdefault(r["product"], []).append(r)
    return {"lines": lines, "req": req, "evidence": evidence, "ok": edges["COMPATIBLE_WITH"] | edges["UNDECLARED"],
            "compat": edges["COMPATIBLE_WITH"], "undeclared": edges["UNDECLARED"], "fails": fails, "every": every}


def _line_of(rels: list[dict], version: str | None) -> dict | None:
    """The release line a version belongs to (1.4.0 -> SQLAlchemy 1.4; 1.3.24 -> 1.3.24 where the graph has that line)."""
    if not version:
        return None
    hits = [r for r in rels if version == r["cycle"] or version.startswith(r["cycle"] + ".")]
    return max(hits, key=lambda r: len(r["cycle"]), default=None)


def _aside_breaks(i: int, st: dict, lines: dict, aside: dict, stack, removed: set, raised: dict, bumps: dict) -> None:
    """A component set aside by the plan is kept as pinned, but its release line is still in the graph: when what this
    step runs with breaks it there (SQLAlchemy 1.4 and Flask-SQLAlchemy 2.3: curated, checked in the wheels), raise it
    in this step to the first newer line the graph says runs with it (2.5.1), or leave the set-aside note's TEST."""
    if not aside:
        return
    for p, rels in aside["lines"].items():
        if p in st or p in removed or p not in lines:
            continue
        cur = _line_of(rels, _pin_version(lines[p]))
        if cur is None:
            continue

        def here(q):  # the release of q this step runs with: the plan's, or the version its line pins
            if q in st:
                return st[q]
            line = _line_of(aside["every"].get(q, []), _pin_version(lines.get(q, "")))
            return line and line["name"]
        broken = {q: here(q) for q in aside["req"].get(cur["name"], {})
                  if here(q) and (cur["name"], here(q)) not in aside["ok"]}
        if not broken:
            continue
        newer = sorted((r for r in rels if _v(r["cycle"]) > _v(cur["cycle"]) and r.get("latest")
                        and all((r["name"], b) in aside["ok"] for b in broken.values())), key=lambda r: _v(r["cycle"]))
        if not newer:
            continue  # no line runs with it: the set-aside note says test it, or replace it
        to = newer[0]
        was = _pin_version(lines[p])
        earlier = [b for b in bumps.get(i, []) if b["package"] == p]  # a patch raise this step already made: one line
        for b in earlier:
            bumps[i].remove(b)
            was = b["from"]
        lines[p] = f"{p}=={to['latest']}"
        raised[p] = to["latest"]
        aside.setdefault("raised_at", {}).setdefault(i, set()).add(p)  # what it needs may be raised too (_fixes)
        index = product_index()
        title = lambda q: index.get(q, {}).get("title", q)
        what = ", ".join(f"{title(b.rsplit('-', 1)[0])} {b.rsplit('-', 1)[1]}" for b in broken.values())
        why = "; ".join(aside["req"][cur["name"]].get(q, "") for q in broken)
        bumps.setdefault(i, []).append({
            "package": p, "from": was, "to": f"=={to['latest']}", "by": to["name"],
            "text": f"{title(p)}: {was} → {to['latest']}: the plan set it aside, but this step runs with {what}, and "
                    f"{title(p)} {cur['cycle']} doesn't. {why}. {to['cycle']} is the first line that does"})


def _aside_tests(i: int, st: dict, prev: dict, step_lines: list, aside: dict, removed: set, stack,
                 dev: set = frozenset()) -> list[dict]:
    """Components the plan set aside stay installed as pinned (or as a step raised them), so each step that moves what
    one of them runs with is judged by its graph edges, as the plan's own components are: an undeclared, failing or
    missing pair is TEST, with the range the release declares (django-import-export 2.4: Django 2.0–3.1). A step that
    raises one is judged against everything it then runs with."""
    if not aside:
        return []
    index = product_index()
    title = lambda q: index.get(q, {}).get("title", q)

    def line_at(k: int, p: str) -> str | None:
        return next((x for x in step_lines[k][0] if _req_name(x) == p), None)

    def rel_at(k: int, q: str, state: dict) -> str | None:
        if q in state:
            return state[q]
        hit = _line_of(aside["every"].get(q, []), _pin_version(line_at(k, q) or ""))
        return hit and hit["name"]
    out = []
    for p, plines in sorted(aside["lines"].items()):
        now = line_at(i, p)
        if p in st or p in removed or p in dev or (now is None and p in stack.pins) or p not in stack.components:
            continue
        # pinned: the line its pin is on; a range or not pinned (a stack described by release lines): the line the
        # scan read (vitorfs/bootcamp's django-redis>=4.9.0 is 4.9, which declares redis-py < 3.0: its step 1 moves
        # redis-py to 3.0, and that went unflagged)
        exact = _pin_version(now) if now else None
        cur = _line_of(plines, exact) if exact else \
            next((r for r in plines if r["name"] == f"{p}-{stack.components[p].cycle}"), None)
        if cur is None:
            continue  # older than the graph covers: judged by its own metadata (check_plan)
        changed = now != line_at(i - 1, p)
        for q, spec in sorted(aside["req"].get(cur["name"], {}).items()):
            rq = rel_at(i, q, st)
            if not rq or (not changed and rq == rel_at(i - 1, q, prev)) or (cur["name"], rq) in aside["compat"]:
                continue
            ev, src = aside["evidence"].get((cur["name"], q), ("", ""))
            ev = {"classifier": "classifiers"}.get(ev, ev)
            what = f"{title(q)} {rq.rsplit('-', 1)[1]}"
            pin = f"{p} {exact or (cur['cycle'] if now else cur['latest'] or cur['cycle'])} (set aside)"
            if (cur["name"], rq) in aside["fails"]:
                text = f"{pin} fails with {what}: {aside['fails'][(cur['name'], rq)]}"
            else:
                from .aside import _declared
                declared = _declared(spec)
                text = f"{pin} declares {declared}" + (f" ({ev})" if ev else "") + f", not {what}"
            out.append({"pin": pin, "product": q, "text": text, "source": src, "aside": True})
    return out


def _v(text: str):
    try:
        return Version(text)
    except InvalidVersion:
        return Version("0")


def _stale_patch(pin: str, latest: str | None) -> bool:
    """An exact pin older than its release line's newest patch (flask-restful==0.3.7 in a line judged by 0.3.10)."""
    v = _pin_version(pin)
    try:
        return bool(v and latest) and Version(v) < Version(latest)
    except InvalidVersion:
        return False


def _higher(new: str | None, old: str | None) -> bool:
    """Is new a raise over old? (No old version: any.) A fix never lowers a pin."""
    if not new:
        return False
    try:
        return old is None or Version(new) > Version(old)
    except InvalidVersion:
        return False


def _pin_version(line: str) -> str | None:
    try:
        return _exact(Requirement(line))
    except InvalidRequirement:
        return None


def _title(r: str, rels: dict) -> str:
    rr = rels.get(r)
    if not rr:
        return r
    t = product_index().get(rr["product"], {}).get("title") or rr["product"]
    return f"{t} {rr['cycle']}"


def _from_source(line: str) -> bool:
    """A requirement installed from source (`name @ url`: the project itself, a git URL), not a version on PyPI."""
    try:
        return bool(Requirement(line).url)
    except InvalidRequirement:
        return False


def _req_name(line: str) -> str:
    try:
        return _norm(Requirement(line).name)
    except InvalidRequirement:
        return line


def _conflict_text(line: str) -> str:
    """A pin in a conflict as the user knows it: the project itself (-e .) by name and where its caps are."""
    from .project import PROJECT_URL
    if PROJECT_URL in line:
        return f"{line.split('@')[0].strip()} (-e .: your project's own requirements, in its setup.py or pyproject.toml)"
    return line


def _pin_text(name: str, lines: list[str]) -> str:
    for x in lines:
        try:
            if _norm(Requirement(x).name) == name:
                return x
        except InvalidRequirement:
            continue
    return name
