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
from .build import _django_undeclared, _python_compat, _python_undeclared, _req_compat
from .catalog import product_index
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
    path = CACHE / f"{name}-{version}.json"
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


# --------------------------------------------------------------------------
# The resolver
# --------------------------------------------------------------------------

# Each Python line's newest patch release (check_plan fills it from the graph): uv reads "--python-version 3.8" as
# 3.8.0, so flake8 7.1.2 (Python >= 3.8.1) looked uninstallable on a 3.8 that every image ships as 3.8.20
PY_PATCH: dict[str, str] = {}


def _uv(uv: str, lines: list[str], python: str, lowest: bool = False) -> tuple[int, str, str]:
    python = PY_PATCH.get(python, python)
    try:
        res = subprocess.run([uv, "pip", "compile", "-", "--python-version", python, "--python-platform", PLATFORM,
                              "--no-header", "--annotation-style", "line", "--quiet"]
                             + (["--resolution", "lowest-direct"] if lowest else []),
                             input="\n".join(lines) + "\n", capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 99, "", f"could not run uv ({type(exc).__name__})"
    return res.returncode, res.stdout, res.stderr


_BUILD = re.compile(r"Failed to (?:download and )?build `([^`=]+)==")
_NET = re.compile(r"Failed to fetch|error sending request|dns error|Could not connect|timed out|Network unreachable", re.I)


def resolve(uv: str, lines: list[str], python: str, skip: set[str], lowest: bool = False) -> dict:
    """uv pip compile the lines (minus skip), cached on disk by the exact pin set and Python: a pinned set resolves the
    same way until a pin's release is yanked, so a re-run of the same plan is instant."""
    key = hashlib.sha256(json.dumps([sorted(lines), PY_PATCH.get(python, python), sorted(skip), PLATFORM]
                                    + (["lowest"] if lowest else [])).encode()).hexdigest()[:32]
    path = CACHE.parent / "resolve" / f"{key}.json"
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        pass
    res = _resolve(uv, lines, python, skip, lowest)
    if res["status"] in ("ok", "blocked"):  # never cache "couldn't run"
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(res))
        except OSError:
            pass
    return res


def _resolve(uv: str, lines: list[str], python: str, skip: set[str], lowest: bool = False) -> dict:
    """Packages whose metadata can only come from a build that fails today (an old sdist) are left out and listed;
    anything else that fails is a real conflict."""
    left_out = []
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
            return {"status": "ok", "resolved": resolved, "via": via, "left_out": left_out}
        b = _BUILD.search(err)
        if b and _norm(b.group(1)) not in skip:
            skip = skip | {_norm(b.group(1))}
            left_out.append(_norm(b.group(1)))
            continue
        if code == 99 or (_NET.search(err) and "No solution found" not in err):
            return {"status": "unchecked", "detail": "the resolver couldn't run or reach PyPI", "left_out": left_out}
        cause = " ".join(x.strip() for x in err.splitlines() if x.strip() and not x.strip().startswith("hint:"))
        cause = re.sub(r"^error: No solution found when resolving dependencies:?\s*", "", cause)
        cause = re.sub(r"\s*cause:\s*", " ", cause).strip()
        mentioned = sorted({_norm(Requirement(x).name) for x in use
                            if re.search(rf"(?<![\w-]){re.escape(_norm(Requirement(x).name))}(?![\w-])", _norm(err))})
        return {"status": "blocked", "detail": cause[:400], "mentioned": mentioned, "left_out": left_out}
    return {"status": "unchecked", "detail": "too many packages fail to build", "left_out": left_out}


# --------------------------------------------------------------------------
# A plan, step by step
# --------------------------------------------------------------------------

def check_plan(conn, plan, stack, resolver: bool = True, metadata: bool = True, progress=None) -> dict:
    """Per step: bumps of outside pins, how outside pins stand with what moves, and the resolver's verdict."""
    index = product_index()
    raw_states = [dict(plan.start)]
    for s in plan.steps:
        st = dict(raw_states[-1])
        for a, b in s.moves:
            if a.rsplit("-", 1)[0] != b.rsplit("-", 1)[0]:  # a replacement: the old package goes (django-rest-auth)
                st.pop(a.rsplit("-", 1)[0], None)
            st[b.rsplit("-", 1)[0]] = b
        raw_states.append(st)
    names = sorted({r for st in raw_states for r in st.values()})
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
    step_lines = []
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
                why = (f"the release you pin doesn't import with this step; lockstep verify installed {v} with it, and "
                       "it imports" if getattr(step, "raise_why", {}).get(n) == "verify" else
                       f"the release you pin doesn't install with this step; {v} is the smallest release uv finds that does")
                bumps.setdefault(i, []).append({"package": n, "from": was, "to": f"=={v}", "by": "",
                                                "text": f"{n} {was} → {v}: {why}"})
                current[n] = raised[n] = v
        removed_at.append(set(removed))
        for b in bumps.get(i, []):
            spec_now[b["package"]] = f"{b['package']}{b['to']}"
        lines = {n: x for n, x in spec_now.items() if n not in removed}
        for p, r in st.items():
            if p not in pypi_products or (p in stack.components and stack.components[p].provided_by == "os"):
                continue
            unmoved = states[0].get(p) == r
            lines[p] = pins[p] if unmoved and p in pins else f"{p}=={rels[r]['latest']}"
        for p in list(stack.unknown) + list(stack.components):
            if p not in st and p in pins and p not in removed:
                lines[p] = pins[p]  # outside the graph, or set aside by the plan: as the project pins it
        for n, v in raised.items():
            if v is None:
                lines.pop(n, None)  # dropped (lockstep verify): nothing needs it any more
            elif n not in removed and not (n in st and states[0].get(n) != st.get(n)):
                lines[n] = f"{n}=={v}"  # raised by an earlier step (fixes), unless the plan has moved it since
        py = rels[st["python"]]["cycle"] if st.get("python") in rels else None
        step_lines.append((sorted(lines.values(), key=str.lower), py))
    online = (resolver or metadata) and pypi_reachable()
    uv = find_uv() if resolver else None
    if (resolver or metadata) and not online:
        resolver = metadata = False
        results = [{"status": "unchecked", "detail": "PyPI isn't reachable (offline?), so the pin checks didn't run"}] * len(states)
    elif not resolver:
        results = [{"status": "unchecked", "detail": "resolver check skipped (--no-check)"}] * len(states)
    elif not uv:
        results = [{"status": "unchecked", "detail": "uv not found (pip install uv)"}] * len(states)
    elif not any(lines for lines, _ in step_lines):
        results = [{"status": "unchecked", "detail": "no Python packages"}] * len(states)  # a Node.js app: nothing to resolve
    elif step_lines[0][1] is None:
        results = [{"status": "unchecked", "detail": "the stack has no Python version"}] * len(states)
    else:
        base = resolve(uv, *step_lines[0], set())
        skip = set(base.get("left_out", []))
        if base["status"] == "unchecked":  # the resolver can't run at all: don't wait on it once per step
            results = [base] * len(states)
        else:
            done = [0]

            lock_only = {_norm(n) for n in (getattr(stack, "lock_only", []) or [])}

            def one(x):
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
                results = [base] + list(pool.map(one, step_lines[1:]))
        if skip:
            out["notes"].append(f"uv can't read {', '.join(sorted(skip))}'s requirements without building it from "
                                "source, and that build fails today (an old source release), so the resolver leaves it "
                                "out at every step; pip install would fail on it too.")
        stale_all = sorted({n for r in results for n in r.get("lock_only_left_out", [])})
        if stale_all:
            out["notes"].append(f"Pins found only in a lock file ({', '.join(stale_all)}) were left out of the resolver check "
                                "where they alone stood in the way: a lock file that no manifest uses may be stale.")
        if base["status"] == "blocked":
            out["notes"].append(f"Your pins as they are don't resolve today: {base['detail']}")
    out["fixes"] = _fixes(uv, plan, states, step_lines, results, moved, outside, stack, removed_at, skip, pins, rels) \
        if uv and len(results) == len(states) and results[0]["status"] != "unchecked" else []
    out["start"] = results[0]
    out["start_lines"], out["start_python"] = step_lines[0]
    out["states"] = states  # {product: release} before and after each step (lockstep verify)

    # 3. Each outside pin against what a step moves, from the pin's own metadata
    resolved0 = results[0].get("resolved", {})
    versions = {}
    for n, t in outside.items():
        try:
            v = _exact(Requirement(t)) or resolved0.get(n)
        except InvalidRequirement:
            v = None
        if v:
            versions[n] = v
    metas = {}
    if metadata and versions:
        with ThreadPoolExecutor(max_workers=16) as pool:
            metas = dict(zip(versions, pool.map(lambda n: _fetch_meta(n, versions[n]), versions)))
    bumped: set[str] = set()
    for i, s in enumerate(plan.steps, 1):
        st, r = states[i], results[i]
        bumped |= {b["package"] for b in bumps.get(i, [])}
        via = r.get("via") or results[0].get("via") or {}
        test, silent = [], []
        for p in moved[i - 1]:
            target = {"cycle": rels[st[p]]["cycle"], "latest": rels[st[p]]["latest"]}
            for n in sorted(outside):
                if n in bumped or n in removed_at[i]:
                    continue  # raised to a range (the resolver picks the version), or removed by an earlier step
                pin = f"{n} {versions.get(n, '(unpinned)')}"
                meta = metas.get(n)
                if meta is None:
                    if p == "python" or n in via.get(p, []):
                        silent.append(f"{pin}: its metadata couldn't be read")
                    continue
                verdict, text = _support(meta, p, target)
                if verdict == "test":
                    test.append({"pin": pin, "product": p, "text": f"{pin} {text}", "source": meta["source"]})
                elif verdict == "silent":
                    silent.append(f"{pin} {text}")
            # components in the graph that plug into p (the catalog says they constrain it) but whose release here
            # declares nothing about it: no edge to check, so say so
            for q, rq in sorted(st.items()):
                if q != p and p in (index.get(q, {}).get("requires") or []) and (rq, p) not in says \
                        and p in ("python", "django", "flask", "wagtail"):
                    silent.append(f"{_title(rq, rels)} says nothing about which {index[p]['title']} versions it supports")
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
                status, detail, conflict = "unchecked", "your pins don't resolve at the start either (see the notes)", []
        prev = {_req_name(x): x for x in step_lines[i - 1][0]}
        now = {_req_name(x): x for x in step_lines[i][0]}
        out["steps"][s.n] = {
            "lines": step_lines[i][0], "python": step_lines[i][1],  # the whole pin set after the step (lockstep verify)
            # the requirement lines this step changes, to paste into the project's pin file
            "edits": [x for n, x in now.items() if prev.get(n) != x] + [f"remove {n}" for n in prev if n not in now]
                     # npm packages a step moves, as package.json takes them
                     + [f"{p}@{rels[st[p]]['latest']}" for p in moved[i - 1]
                        if index.get(p, {}).get("ecosystem") == "npm" and rels.get(st[p], {}).get("latest")],
            "bumps": bumps.get(i, []),
            "conflicts": conflicts.get(i, []),
            "outside_test": test,
            "unchecked": silent,
            "resolver": {"status": status, "detail": detail, "left_out": r.get("left_out", []),
                         "conflict": [_pin_text(c, step_lines[i][0]) for c in conflict]},
        }
    return out


def _fixes(uv, plan, states, step_lines, results, moved, outside, stack, removed_at, skip, pins=None, rels=None) -> list[dict]:
    """The first step uv can't install because of a pin outside the graph (or set aside by the plan) on its own: does
    some release of it install with the step? Then raise it in that step. Does none? Then one step before it replaces
    or removes the package, and the rest of the plan is checked without it (api.checked_plan applies these and checks
    again). The start isn't fixed here: pins that don't resolve today are the project's to sort out first."""
    if results[0]["status"] == "blocked":
        return []
    graph_side = set(stack.components)
    for i in range(1, len(states)):
        r = results[i]
        if r["status"] != "blocked":
            continue
        lines, py = step_lines[i]
        pins, rels = pins or {}, rels or {}
        # outside the graph, set aside by the plan, or a component the plan keeps whose line is still the project's own
        # pin (click==7.1.1 under a Flask 2.0.3 that needs click>=7.1.2: a patch raise inside the same release line)
        same_line = lambda m: m in states[i] and pins.get(m) and _pin_text(m, lines) == pins.get(m)
        eligible = lambda m: m not in moved[i - 1] and m not in removed_at[i] and \
            (m in outside or (m in graph_side and m not in states[i]) or same_line(m))
        def raise_to(c: str, cur: list[str], res: dict) -> list[dict] | None:
            """c resolved with the step once unpinned: raise it to the smallest release that installs."""
            pin = _pin_text(c, lines)
            low = resolve(uv, [x for x in cur if _req_name(x) != c] + [f"{c}>{_pin_version(pin)}" if _pin_version(pin) else c],
                          py, skip, lowest=True)
            ver = (low.get("resolved", {}).get(c) if low["status"] == "ok" else None) or res["resolved"][c]
            if not _higher(ver, _pin_version(pin)):
                return None  # never lower a pin (pylint 2.3.1 -> 2.3.0 only because 2.3.0 lacks the isort<5 bound)
            if same_line(c) and resolve_cycle(c, ver) != rels.get(states[i][c], {}).get("cycle"):
                return None  # it would leave the release line the plan keeps it on
            return [{"n": plan.steps[i - 1].n, "package": c, "action": "raise", "version": ver, "pin": pin}]

        # First each blocker alone, the pins this step didn't change first: Netflix/security_monkey's step raises
        # marshmallow to 3, and its swag-client 0.4.7 (marshmallow<3) is the pin to raise (3.0.0 resolves), not to remove
        prev_lines = step_lines[i - 1][0]
        alone = sorted((m for m in r.get("mentioned", []) if eligible(m)),
                       key=lambda m: _pin_text(m, lines) != _pin_text(m, prev_lines))
        for c in alone:
            cur = [x for x in lines if _req_name(x) != c] + [c]
            res = resolve(uv, cur, py, skip)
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
            res = resolve(uv, cur, py, skip)
        if not loose_names:
            continue
        c = loose_names[0]
        pin = _pin_text(c, lines)
        if res["status"] == "ok" and c in res.get("resolved", {}):
            return raise_to(c, cur, res) or []  # or the step stays BLOCKED, and says so
        # no release allows the step, or only one whose old source release doesn't build today
        if (res["status"] == "blocked" and c in res.get("mentioned", [])) or c in res.get("left_out", []):
            m = re.search(rf"{re.escape(pin)} depends on ([^\s,]+(?:,[<>=!~][^\s,]+)*)", r["detail"]) or \
                re.search(rf"{re.escape(c)}\S* depends on ([^\s,]+(?:,[<>=!~][^\s,]+)*)", res.get("detail", ""), re.I)
            return [{"n": plan.steps[i - 1].n, "package": c, "action": "remove", "pin": pin,
                     "needs": m.group(1) if m else "", "detail": res.get("detail") or r["detail"]}]
        return []
    return []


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


def _req_name(line: str) -> str:
    try:
        return _norm(Requirement(line).name)
    except InvalidRequirement:
        return line


def _pin_text(name: str, lines: list[str]) -> str:
    for x in lines:
        try:
            if _norm(Requirement(x).name) == name:
                return x
        except InvalidRequirement:
            continue
    return name
