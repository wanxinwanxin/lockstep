"""Install and import every step of a plan, each in a throwaway virtualenv made by uv.

The resolver check (pins.py) only shows that a step's pins can be resolved together. This one installs the step's whole
pin set and imports the top-level modules of every pinned package, which is what fails when an old Flask meets a
Werkzeug that removed `url_quote`. An import failure between two releases the graph covers becomes a fact in the graph:
a FAILS_WITH edge carrying the error and its traceback, in place of the COMPATIBLE_WITH (or UNDECLARED) edge that let the
planner pick the pair. The plan is then made again around it, and checked again.

It installs real packages, so it takes minutes, not seconds: it is its own command (`lockstep verify`), not part of the
30 s plan budget. It runs on this machine's platform; a package that can't be installed (no wheel, a source build that
fails) is reported as such, and a step whose Python uv can't provide is not checked.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import platform
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from packaging.requirements import InvalidRequirement, Requirement

from . import graph as G
from .pins import _higher, find_uv

# Imported inside each step's venv: the top-level modules of each named distribution, one at a time
IMPORT_SCRIPT = r'''
import importlib, importlib.metadata as md, json, os, re, sys, traceback
names = json.loads(sys.argv[1])
owner = {}
for d in md.distributions():  # packages_distributions() is Python 3.10+
    dname = d.metadata["Name"]
    tops = (d.read_text("top_level.txt") or "").split()
    if not tops:
        tops = {str(f).split("/")[0][:-3] if str(f).split("/")[0].endswith(".py") else str(f).split("/")[0]
                for f in (d.files or []) if "/" in str(f) or str(f).endswith(".py")}  # no str.removesuffix before 3.9
    for top in tops:
        owner.setdefault(top, dname)
if any(n.lower() == "django" for n in names):
    # Django apps read settings when imported: give them a minimal project
    sys.path.insert(0, sys.argv[2])
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lockstep_verify_settings")
    try:
        import django
        django.setup()
    except Exception:
        pass
SKIP = {"tests", "test", "testing", "docs", "examples", "benchmarks", "scripts", "conftest", "setup"}
TOOLS = {"pip", "setuptools", "wheel", "distribute", "pip-tools"}  # the environment's, not the app's: never imported
names = [n for n in names if n.lower() not in TOOLS]
norm = lambda n: n.lower().replace("_", "-").replace(".", "-")
out = {"owner": owner, "dists": {},
       "versions": {norm(d.metadata["Name"]): d.version for d in md.distributions()},
       # what each installed distribution requires (not its extras'): a failure in a package that runs with a stand-in
       "requires": {norm(d.metadata["Name"]): [norm(m.group(1)) for r in d.requires or [] if "extra ==" not in r
                                               for m in [re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)", r)] if m]
                    for d in md.distributions()}}
for name in names:
    try:
        dist = md.distribution(name)
    except md.PackageNotFoundError:
        out["dists"][name] = {"missing": True}
        continue
    mods = []
    top = dist.read_text("top_level.txt")
    if top:
        mods = [m.strip() for m in top.split() if m.strip()]
    else:
        for f in dist.files or []:
            parts = str(f).split("/")
            if parts[0].endswith((".dist-info", ".egg-info", ".data", ".pth")) or parts[0] in ("..", "bin"):
                continue
            m = parts[0][:-3] if len(parts) == 1 and parts[0].endswith(".py") else (parts[0] if len(parts) > 1 else None)
            if m and m not in mods:
                mods.append(m)
    mods = [m for m in mods if m.isidentifier() and not m.startswith("_") and m not in SKIP]
    res = {"version": dist.version, "modules": mods, "failed": []}
    for m in mods:
        try:
            importlib.import_module(m)
        except BaseException as e:
            res["failed"].append({"module": m, "kind": type(e).__name__, "error": f"{type(e).__name__}: {e}"[:400],
                                  "traceback": traceback.format_exc()[-3000:]})
    out["dists"][name] = res
print("@@JSON@@" + json.dumps(out))
'''

# The project's own Flask app, started the way its server would: the module a Procfile, Dockerfile or .flaskenv names
# (gunicorn 'app:create_app()', FLASK_APP=autoapp.py), else app.py, wsgi.py and the like; a create_app() factory is
# called. With Flask-SQLAlchemy on SQLite, db.create_all() too, in a scratch file: tomasrasymas/flask-restful-api-template
# imports with SQLAlchemy 1.4 and Flask-SQLAlchemy 2.3.2, and fails there.
FLASK_APP_SCRIPT = r'''
import importlib, inspect, json, os, re, sys, traceback
root, cands = sys.argv[1], json.loads(sys.argv[2])
sys.path.insert(0, root)
os.chdir(root)
out = {"tried": [], "app": None}
def absent(e):
    # a module the venv doesn't have at all (no installed package, the standard library nor the project provides it):
    # its top-level name. A missing submodule of an installed package (django.utils.six) is not absent: an API removal
    name = getattr(e, "name", None) if isinstance(e, ImportError) else None
    if not name:
        return None
    import importlib.util
    try:
        return name.split(".")[0] if importlib.util.find_spec(name.split(".")[0]) is None else None
    except BaseException:
        return None
def is_app(obj):
    try:
        import flask
        return isinstance(obj, flask.Flask)
    except Exception:
        return False
def failed(mod, stage, e):
    out["tried"].append({"module": mod, "stage": stage, "kind": type(e).__name__, "error": f"{type(e).__name__}: {e}"[:400],
                         "traceback": traceback.format_exc()[-3000:], "absent": absent(e)})
for mod, attr in cands:
    try:
        m = importlib.import_module(mod)
    except BaseException as e:
        failed(mod, "import", e)
        continue
    obj = getattr(m, attr, None) if attr else None
    app = obj if is_app(obj) else next((v for v in vars(m).values() if is_app(v)), None)
    factory = obj if callable(obj) and not is_app(obj) else next(
        (getattr(m, f) for f in ("create_app", "make_app", "init_app", "app_factory") if callable(getattr(m, f, None))), None)
    if app is None and callable(factory):
        try:
            need = [p for p in inspect.signature(factory).parameters.values()
                    if p.default is p.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]
        except (TypeError, ValueError):
            need = []
        # a config name: the keys of the config mapping the factory's module holds ({"dev": DevelopmentConfig, ...}),
        # development-like first, then the usual names
        keys = [k for v in vars(sys.modules.get(factory.__module__) or m).values() if isinstance(v, dict) and v
                and all(isinstance(x, type) for x in v.values()) for k in v if isinstance(k, str)]
        keys = sorted(dict.fromkeys(keys), key=lambda k: not k.lower().startswith(("dev", "default", "local", "test")))
        names = list(dict.fromkeys(keys + ["development", "default", "testing", "production"]))
        for args in ([()] if not need else [(x,) for x in names]):
            try:
                app = factory(*args)
                break
            except KeyError as e:  # not a config name it knows: try the next
                if args == (names[-1],):
                    failed(mod, "create_app", e)
            except BaseException as e:
                failed(mod, "create_app", e)
                break
    if not is_app(app):
        continue
    out["app"] = {"module": mod, "routes": len(list(app.url_map.iter_rules()))}
    ext = app.extensions.get("sqlalchemy")
    db = getattr(ext, "db", ext)
    uri = str(app.config.get("SQLALCHEMY_DATABASE_URI") or "")
    if db is not None and hasattr(db, "create_all") and uri.startswith("sqlite"):
        try:
            with app.app_context():
                db.create_all()
            out["app"]["db"] = "db.create_all() on SQLite"
        except BaseException as e:
            # SQLite is verify's stand-in for the app's database: a column type it can't create there (SamR1/FitTrackee's
            # ARRAY, PostgreSQL's) says nothing about the step, which read "Fix: step 8 ... can't render ARRAY". Class
            # paths and addresses shortened first, so the column's type survives the clip and the text is the same each run
            said = re.sub(r" object at 0x[0-9a-fA-F]+", "", f"{type(e).__name__}: {e}".split("\n")[0])
            said = re.sub(r"<(?:class ')?(?:[\w]+\.)*(\w+)'?>", r"\1", said)[:200]
            if type(e).__name__ in ("CompileError", "UnsupportedCompilationError", "NotSupportedError") or (
                    type(e).__name__ == "OperationalError" and "sqlite" in type(e).__module__ + str(e).lower()):
                out["app"]["db_stand_in"] = said
            else:
                failed(mod, "db.create_all()", e)
            out["app"]["db_failed"] = True
    # then every module of the app's own package (blueprints the factory doesn't register, commands, tasks), not only
    # what creating the app reaches; tests aside. The first that fails is the step's failure, as a start failure is
    import pkgutil
    top = (getattr(app, "import_name", None) or mod).split(".")[0]
    pkg = sys.modules.get(top)
    mods = 0
    if pkg is not None and getattr(pkg, "__path__", None) and \
            os.path.realpath(list(pkg.__path__)[0]).startswith(os.path.realpath(root) + os.sep):
        for mm in pkgutil.walk_packages(pkg.__path__, top + ".", onerror=lambda name: None):
            if any(p.startswith("test") for p in mm.name.split(".")[1:]):
                continue
            try:
                importlib.import_module(mm.name)
                mods += 1
            except BaseException as e:
                failed(mm.name, "import", e)
                out["app"]["modules_failed"] = True
                break
    out["app"]["modules"] = mods
    break
print("@@JSON@@" + json.dumps(out))
'''
APP_FILES = ("wsgi.py", "autoapp.py", "app.py", "application.py", "run.py", "main.py", "server.py", "manage.py")
REMOVED_STDLIB = {"distutils", "imp", "asynchat", "asyncore", "smtpd", "cgi", "cgitb", "crypt", "pipes", "telnetlib"}


def _project_root(source: str | None, work: Path) -> Path | dict | None:
    # The project's code, for the app check (lockstep/project.py). None: nothing to check.
    from .project import fetch
    return fetch(source, work / "project")


def flask_project(source: str | None, work: Path, named: str | None = None) -> dict | None:
    """The Flask app to start at each step: the one given (check's --app, module:object or path/to/file.py:object),
    else the modules a Procfile, Dockerfile, entrypoint script or .flaskenv names, then app.py, wsgi.py and the like
    (at the top or inside the package), then a package with create_app. Looked for at the top, in src/, then in the
    folders a deploy builds from (testdrivenio/flask-on-docker: services/web). None: nothing to check."""
    root = _project_root(source, work)
    if not isinstance(root, Path):
        return root
    if named:  # searx/searx: searx/webapp.py's app, which uwsgi.ini starts
        mod, _, attr = named.partition(":")
        mod = (mod[:-3] if mod.endswith(".py") else mod).strip("/").replace("/", ".")
        rel = mod.replace(".", "/")
        base = next((b for b in _flask_bases(root) if (b / (rel + ".py")).is_file() or (b / rel / "__init__.py").is_file()),
                    None)
        if base is None:
            return {"skip": f"--app {named}: no such module in the project (module:object, or path/to/file.py:object, "
                            "from the project's top)"}
        return {"kind": "flask", "root": str(base), "candidates": [[mod, attr or None]], "from": "--app"}
    for base, mod, attr in _flask_named_below(root):
        rest = [c for c in _flask_candidates(base) if c[0] != mod]
        return {"kind": "flask", "root": str(base), "candidates": ([[mod, attr]] + rest)[:4]}
    for base in _flask_bases(root):
        uniq = _flask_candidates(base)
        if uniq:
            return {"kind": "flask", "root": str(base), "candidates": uniq[:4]}
    return {"skip": _template_skip(root, list(APP_FILES[:-1]) + ["__init__.py"], "Flask app module")
            or "found no Flask app module (app.py, wsgi.py, create_app, a Procfile's or entrypoint's gunicorn line)"}


def _flask_bases(root: Path) -> list[Path]:
    """Where a Flask app may sit: the top, src/, then folders up to three down that a deploy builds from (a Dockerfile,
    a Procfile or a requirements file in them), the shallowest first."""
    more = set()
    for pat in ("Dockerfile*", "Procfile", "requirements*.txt"):
        for depth in ("*/", "*/*/", "*/*/*/"):
            for p in root.glob(depth + pat):
                if p.is_file() and not _skipped_part(p.relative_to(root)):
                    more.add(p.parent)
    bases = [root, root / "src"] + sorted(more - {root, root / "src"}, key=lambda p: (len(p.parts), str(p)))
    return [b for b in bases if b.is_dir()]


# files that start the app in a deploy: a gunicorn line or FLASK_APP in them names the app module
_START_FILES = ("Procfile*", ".flaskenv", ".env", "Dockerfile*", "docker-compose*.y*ml", "compose*.y*ml", "app.json",
                "*.ini", "gunicorn*.py", "Makefile", "*.sh")
_START_DIRS = ("", "conf/", "docker/", "deploy/", "scripts/", "bin/", "etc/")


_FLASK_APP_RE = re.compile(r"FLASK_APP\s*[=:]\s*['\"]?([\w./]+?)(?:\.py)?(?::(\w+))?['\"\s]")


def _flask_named_below(root: Path) -> list[tuple[Path, str, str | None]]:
    """FLASK_APP that the top's deploy files name but that isn't at the top: the folder below that has it, as the
    Dockerfile's WORKDIR would be (lucyparsons/OpenOversight: docker-compose.yml's FLASK_APP: app is OpenOversight/app,
    its Dockerfile's last WORKDIR; verify found no app). [(folder, module, attribute)]."""
    out = []
    files = sorted({p for d in _START_DIRS for pat in _START_FILES for p in root.glob(d + pat) if p.is_file()})
    for p in files:
        for mm in _FLASK_APP_RE.finditer(p.read_text(errors="ignore")[:50000] + "\n"):
            mod, attr = mm.group(1).replace("/", "."), mm.group(2)
            rel = mod.replace(".", "/")
            if (root / (rel + ".py")).is_file() or (root / rel / "__init__.py").is_file():
                continue
            n = len(rel.split("/"))
            for depth in ("*/", "*/*/"):
                for hit in sorted(root.glob(depth + rel + ".py")) + sorted(root.glob(depth + rel + "/__init__.py")):
                    if not _skipped_part(hit.relative_to(root)):
                        out.append((hit.parents[n] if hit.name == "__init__.py" else hit.parents[n - 1], mod, attr))
    return out


def _flask_candidates(root: Path) -> list[list]:
    cands: list[list] = []
    files = sorted({p for d in _START_DIRS for pat in _START_FILES for p in root.glob(d + pat) if p.is_file()},
                   key=lambda p: (len(p.relative_to(root).parts), not p.name.startswith(("Procfile", ".flaskenv")), str(p)))
    for p in files:
        text = p.read_text(errors="ignore")[:50000]
        for mm in _FLASK_APP_RE.finditer(text + "\n"):
            cands.append([mm.group(1).replace("/", "."), mm.group(2)])
        for line in text.splitlines():
            if re.search(r"\bgunicorn\b", line):  # its app is the module:name argument, wherever the options put it
                for mm in re.finditer(r"(?:^|[\s'\"=\[])([A-Za-z_][\w.]*):([A-Za-z_]\w*)", line):
                    cands.append([mm.group(1), mm.group(2)])
    for f in APP_FILES:
        p = root / f
        if p.is_file() and re.search(r"\bFlask\b|\b(create|make|init)_app\b|import app\b|\bapp_factory\b",
                                     p.read_text(errors="ignore")):
            cands.append([f[:-3], None])
    pkgs = sorted(x for x in root.iterdir() if x.is_dir() and (x / "__init__.py").is_file() and not _skipped_part(Path(x.name, "x")))
    for d in pkgs:  # the package's own wsgi.py or app.py (spiral-project/ihatemoney: ihatemoney/wsgi.py)
        for f in APP_FILES[:-1]:  # not manage.py: inside a package it's rarely the app
            p = d / f
            if p.is_file() and re.search(r"\bFlask\(|\b(create|make|init)_app\b|\bapp_factory\b", p.read_text(errors="ignore")):
                cands.append([f"{d.name}.{f[:-3]}", None])
    for d in pkgs:
        init = d / "__init__.py"
        if re.search(r"def (create|make|init)_app\b|def app_factory\b|=\s*Flask\(", init.read_text(errors="ignore")):
            cands.append([d.name, None])
    seen, uniq = set(), []
    for c in cands:
        if (root / (c[0].replace(".", "/") + ".py")).is_file() or (root / c[0].replace(".", "/") / "__init__.py").is_file():
            if c[0] not in seen:
                seen.add(c[0])
                uniq.append(c)
    return uniq


def django_project(source: str | None, work: Path, settings: str | None = None) -> dict | None:
    """The Django project to set up at each step: the settings module given (check's --settings), else the one its
    manage.py names (at the top, or one or two folders down, as in src/manage.py). None: nothing to check."""
    root = _project_root(source, work)
    if not isinstance(root, Path):
        return root
    found = sorted((p for p in list(root.glob("manage.py")) + list(root.glob("*/manage.py")) + list(root.glob("*/*/manage.py"))
                    if not _skipped_part(p.relative_to(root))), key=lambda p: len(p.parts))
    exists = lambda base, mod: (base / (mod.replace(".", "/") + ".py")).is_file() or \
        (base / mod.replace(".", "/") / "__init__.py").is_file()
    if settings:
        base = next((b for b in [m.parent for m in found] + [root] if exists(b, settings)), None)
        if base is None:
            return {"skip": f"--settings {settings}: no such module in the project (a dotted path from the folder "
                            "manage.py is in)"}
        return {"kind": "django", "root": str(base), "settings": settings, "from": "--settings", "alternatives": []}
    for manage in found:
        m = re.search(r"DJANGO_SETTINGS_MODULE['\"]\s*,\s*['\"]([\w.]+)['\"]", manage.read_text(errors="ignore"))
        if m and exists(manage.parent, m.group(1)):
            return {"kind": "django", "root": str(manage.parent), "settings": m.group(1),
                    "alternatives": _fallbacks(manage.parent, m.group(1))}
    # manage.py names none: the deploy sets it (babybuddy/babybuddy: its docker-compose files and app.json do), else the
    # project's settings module, a production one first. Passed as --settings would be (DJANGO_SETTINGS_MODULE).
    for manage in found:
        base = manage.parent
        for mod, where in _deploy_settings(root, base):
            if exists(base, mod):
                return {"kind": "django", "root": str(base), "settings": mod, "from": where,
                        "alternatives": _fallbacks(base, mod)}
        mods = _settings_modules(base)
        if mods:
            return {"kind": "django", "root": str(base), "settings": mods[0], "from": "the project's settings modules",
                    "alternatives": _fallbacks(base, mods[0])}
    if found:
        return {"skip": "found no settings module: manage.py, the deploy files and the project name none (name one with "
                        "--settings)"}
    return {"skip": _template_skip(root, ["manage.py"], "manage.py") or "found no manage.py"}


def _template_skip(root: Path, names: list[str], what: str) -> str | None:
    """Why no app was found, when a project template's folder has one: said so, never set up and blamed."""
    for name in names:
        for p in sorted(list(root.glob("*/" + name)) + list(root.glob("*/*/" + name))):
            part = _template_part(p.relative_to(root))
            if part:
                return (f"found no {what} outside {part}/, a project template's folder: its files are template code "
                        "until the template is rendered, so they aren't started or imported")
    return None


_SETTINGS_RE = re.compile(r"DJANGO_SETTINGS_MODULE['\"]?\s*[,:=]\s*['\"]?([A-Za-z_][\w.]*\w)")
# settings meant for tests or CI, a developer's machine, or examples: tried only when nothing else names one
_NOT_DEPLOY = re.compile(r"(^|[._])(test|tests|testing|travis|ci|local|dev|development|example|sample)($|[._])")


def _deploy_settings(root: Path, base: Path) -> list[tuple[str, str]]:
    """Settings modules the project's deploy files set (wsgi.py, Dockerfile, docker-compose, Procfile, app.json, .env
    examples), deploy-like names first, then the rest: [(module, file)]."""
    files = sorted({p for d in {root, base} for pat in ("Dockerfile*", "docker-compose*.y*ml", "compose*.y*ml", "Procfile",
                                                       "app.json", "*.env*", ".env*", "env.*", "*/wsgi.py", "*/asgi.py",
                                                       "*/*/wsgi.py", "*/*/asgi.py")
                    for p in d.glob(pat) if p.is_file() and not _skipped_part(p.relative_to(root))},
                   key=lambda p: (next(k for k, w in enumerate(("wsgi.py", "asgi.py", "Dockerfile", "docker-compose", "compose",
                                                                  "Procfile", "")) if w in p.name), str(p)))
    found = []
    for f in files:
        text = f.read_text(errors="ignore")[:200_000]
        for m in _SETTINGS_RE.finditer(text):
            found.append((m.group(1), str(f.relative_to(root))))
        for m in re.finditer(r'"DJANGO_SETTINGS_MODULE"\s*:\s*\{[^}]*?"value"\s*:\s*"([\w.]+)"', text):  # app.json
            found.append((m.group(1), str(f.relative_to(root))))
    seen, out = set(), []
    for mod, where in sorted(found, key=lambda x: bool(_NOT_DEPLOY.search(x[0].lower()))):
        if mod not in seen:
            seen.add(mod)
            out.append((mod, where))
    return out


# what a Django settings module has: Django's own settings assigned at the top level, or another settings module's
# star import (config/settings/local.py: `from .base import *`)
_SETTINGS_TEXT = re.compile(r"^(?:(?:INSTALLED_APPS|DATABASES|ROOT_URLCONF|SECRET_KEY|MIDDLEWARE)\s*\+?=|from\s+[\w.]+\s+"
                            r"import\s+\*)", re.M)


def _is_settings(p: Path) -> bool:
    """A Django settings module, not a module of that name that reads them (OpenSlides/OpenSlides@3.1:
    openslides/saml/settings.py, its SAML plugin's helpers, imports django.conf.settings and onelogin and sets none;
    verify set the project up with it and failed at every step)."""
    try:
        text = p.read_text(errors="ignore")[:200_000]
    except OSError:
        return False
    return not re.search(r"^from\s+django\.conf\s+import\s+[^\n]*\bsettings\b", text, re.M) or bool(_SETTINGS_TEXT.search(text))


def _settings_modules(base: Path) -> list[str]:
    """The project's settings modules (a settings.py, or a settings/ package's modules), production-like first."""
    mods = []
    for p in list(base.glob("*/settings.py")) + list(base.glob("*/*/settings.py")):
        if not _skipped_part(p.relative_to(base)) and _is_settings(p):
            mods.append(".".join(p.relative_to(base).with_suffix("").parts))
    for pkg in list(base.glob("*/settings/__init__.py")) + list(base.glob("*/*/settings/__init__.py")):
        if _skipped_part(pkg.relative_to(base)):
            continue
        for p in sorted(pkg.parent.glob("*.py")):
            if p.name != "__init__.py" and _is_settings(p):
                mods.append(".".join(p.relative_to(base).with_suffix("").parts))
    rank = lambda m: (bool(_NOT_DEPLOY.search(m.lower())),
                      next((k for k, w in enumerate(("production", "prod", "base", "common", "settings"))
                            if m.lower().endswith(w)), 9), m)
    return sorted(mods, key=rank)


def _fallbacks(base: Path, chosen: str) -> list[str]:
    """The project's other settings modules, for when the chosen one imports what the requirements don't install:
    deploy-like ones first (production, base), then those for tests or CI (made to run without a developer's tools),
    then the rest (local, dev). Only modules in the same package as the chosen one, when it has one."""
    pkg = chosen.rsplit(".", 1)[0] if "." in chosen else ""
    mods = [m for m in _settings_modules(base) if m != chosen and (not pkg or m.rsplit(".", 1)[0] == pkg)]
    ci = re.compile(r"(^|[._])(test|tests|testing|ci|travis)($|[._])")
    return sorted(mods, key=lambda m: (2 if _NOT_DEPLOY.search(m.lower()) and not ci.search(m.lower()) else
                                       1 if ci.search(m.lower()) else 0))  # stable: _settings_modules' order within


def _template_part(rel: Path) -> str | None:
    """The first part of a path in a project template ({{cookiecutter.project_slug}}/, {% if ... %}): Jinja, not Python,
    until the template is rendered. cookiecutter/cookiecutter-django: verify set up {{cookiecutter.project_slug}}'s
    settings and reported the app failing with "SyntaxError: invalid syntax (__init__.py, line 1)" at every step."""
    return next((x for x in rel.parts if "{{" in x or "{%" in x), None)


def _skipped_part(rel: Path) -> bool:
    return any(x.lower().startswith(("test", "doc", "example")) or x in ("node_modules", ".venv", "venv")
               for x in rel.parts[:-1]) or _template_part(rel) is not None


# The project's own Django code, set up the way its server would: its settings module (from manage.py or its deploy
# files), django.setup() (which imports every app's admin), its ROOT_URLCONF (the views, and with them the models,
# forms and packages they use), then Django's system checks, as `manage.py check --settings=<module>` runs them (the
# admin classes, fields, urls), and every app's template tags. babybuddy/babybuddy: django-import-export 2.4's admin
# fails the checks on Django 4.1; easy-thumbnails 2.8.1's template tags don't import on 5.1.
DJANGO_PROJECT_SCRIPT = r'''
import importlib, json, os, pkgutil, re, sys, traceback
root, settings = sys.argv[1], sys.argv[2]
sys.path.insert(0, root)
os.chdir(root)
os.environ["DJANGO_SETTINGS_MODULE"] = settings
out = {"tried": [], "app": None}
def absent(e):
    # a module the venv doesn't have at all (no installed package, the standard library nor the project provides it):
    # its top-level name. A missing submodule of an installed package (django.utils.six) is not absent: an API removal
    name = getattr(e, "name", None) if isinstance(e, ImportError) else None
    if not name:
        return None
    import importlib.util
    try:
        return name.split(".")[0] if importlib.util.find_spec(name.split(".")[0]) is None else None
    except BaseException:
        return None
stage = "django.setup()"
try:
    import django
    django.setup()
    stage = "its urls"
    from django.conf import settings as S
    importlib.import_module(S.ROOT_URLCONF)
    from django.urls import get_resolver
    out["app"] = {"module": settings, "routes": len(get_resolver().url_patterns), "kind": "django"}
    stage = "manage.py check"
    from django.core.management import call_command
    call_command("check", verbosity=0)
    out["app"]["check"] = True
    from django.apps import apps
    tags = 0
    for cfg in apps.get_app_configs():
        stage = f"{cfg.name}'s template tags"
        try:
            pkg = importlib.import_module(cfg.name + ".templatetags")
        except ModuleNotFoundError as e:
            if e.name in (cfg.name + ".templatetags", cfg.name):
                continue
            raise
        for m in pkgutil.iter_modules(getattr(pkg, "__path__", [])):
            stage = f"{cfg.name}'s template tags ({m.name})"
            importlib.import_module(f"{cfg.name}.templatetags.{m.name}")
            tags += 1
    out["app"]["template_tags"] = tags
    # Every app's migrations, imported as `migrate` imports them, with no database (vitorfs/parsifal: a migration
    # imports django.utils.timezone.utc, gone in Django 5.0; manage.py check passed and the step read "Safe")
    stage = "its migrations"
    from django.db.migrations.loader import MigrationLoader
    out["app"]["migrations"] = len(MigrationLoader(None, ignore_no_migrations=True).disk_migrations)
    # then every other module of the project's own apps (management commands, signals, tasks, forms no view imports),
    # not only what its urls reach; tests aside
    real = os.path.realpath(root) + os.sep
    mods = 0
    for cfg in apps.get_app_configs():
        if not os.path.realpath(cfg.path).startswith(real) or not hasattr(cfg.module, "__path__"):
            continue
        for m in pkgutil.walk_packages(cfg.module.__path__, cfg.name + ".", onerror=lambda name: None):
            if any(p.startswith("test") or p == "migrations" for p in m.name.split(".")[len(cfg.name.split(".")):]):
                continue
            stage = f"importing {m.name}"
            try:
                importlib.import_module(m.name)
            except LookupError as e:
                # what Django loads, no more: a module that needs an app the settings don't install is one Django never
                # imports (an app's admin module is imported by the admin's autodiscover, only when django.contrib.admin
                # is installed). Django-CRM/Django-CRM: common/admin.py registers models, and the admin isn't installed
                label = re.match(r"No installed app with label '([^']+)'", str(e))
                if not label:
                    raise
                out["app"].setdefault("not_imported", []).append(
                    f"{m.name}: needs app {label.group(1)}, not in INSTALLED_APPS")
                continue
            mods += 1
    out["app"]["modules"] = mods
    out["app"]["complete"] = True
except BaseException as e:
    text = str(e) if str(e).startswith(type(e).__name__ + ":") else f"{type(e).__name__}: {e}"  # SystemCheckError's own
    out["tried"].append({"module": settings, "stage": stage, "kind": type(e).__name__, "error": text[:400],
                         "traceback": traceback.format_exc()[-3000:], "absent": absent(e)})
print("@@JSON@@" + json.dumps(out))
'''


ENV_EXAMPLES = (".env.example", ".env.sample", ".env.template", ".env.dist", "example.env", "env.example")
# then per-environment examples (bookwyrm-social/bookwyrm: .env.dev.example, .env.prod.example), a development one first:
# a production example points at hosts (PostgreSQL, Redis, S3) that aren't there. Never a plain .env: only examples
_ENV_PER = re.compile(r"^\.env\.([\w-]+)\.(example|sample|template)$")


def _env_examples(root: Path) -> list[str]:
    """The project's example environment files, in the order verify tries them (env_example)."""
    named = [n for n in ENV_EXAMPLES if (root / n).is_file()]
    per = sorted((p.name for p in root.iterdir() if p.is_file() and _ENV_PER.match(p.name)),
                 key=lambda n: (0 if _ENV_PER.match(n).group(1).lower() in ("dev", "development", "local") else
                                2 if _ENV_PER.match(n).group(1).lower() in ("prod", "production") else 1, n))
    return named + per


def env_example(root: str | Path | None) -> tuple[str | None, dict[str, str]]:
    """The project's example environment file and its variables: what its Dockerfile copies in as .env
    (jamescurtin/demo-cookiecutter-flask: COPY .env.example .env; its settings read SEND_FILE_MAX_AGE_DEFAULT with
    environs, and the app doesn't start without it). (None, {}) when there is none."""
    for name in _env_examples(Path(root)) if root and Path(root).is_dir() else ():
        path = Path(root) / name
        if path.is_file():
            out = {}
            for line in path.read_text(errors="replace").splitlines():
                m = re.match(r"^\s*(?:export\s+)?([A-Za-z_]\w*)\s*=\s*(.*?)\s*$", line)
                if m and not line.lstrip().startswith("#"):
                    value = m.group(2)
                    value = value[1:-1] if len(value) > 1 and value[0] == value[-1] and value[0] in "'\"" \
                        else value.split(" #")[0].strip()
                    out[m.group(1)] = value
            return name, out
    return None, {}


def _app_env(work: Path, label: str, root: str | Path | None = None, given: dict | None = None) -> dict:
    """What a deployed app usually gets from its environment, so settings that read it import: the project's example
    environment file (env_example), then a secret, a scratch SQLite database, any host, and production mode, as the
    plan's deploys are (debug on, toddbirchard's Flask tutorials compile their assets at start, and need a cssmin they
    don't install)."""
    db = f"sqlite:///{work}/app-{label}.db"
    # the names tutorials read their database from (flasky's DEV_DATABASE_URL, nuvic/flask_for_startups's DEV_DATABASE_URI)
    dbs = {f"{p}{n}": db for p in ("", "DEV_", "TEST_", "PROD_") for n in ("DATABASE_URL", "DATABASE_URI")}
    return {**env_example(root)[1], **os.environ, **dbs, "SECRET_KEY": "lockstep-verify", "DJANGO_SECRET_KEY": "lockstep-verify",
            "FLASK_ENV": "production", "FLASK_DEBUG": "0", "SQLALCHEMY_DATABASE_URI": db, "DEBUG": "0",
            "DJANGO_DEBUG": "0", "ALLOWED_HOSTS": "*", "DJANGO_ALLOWED_HOSTS": "*", **(given or {})}


def _app_check(py: str, app: dict, work: Path, owner: dict, label: str, had: set | None = None) -> dict:
    """Start the project's own app in the step's venv: Flask (_flask_app) or Django (its settings and urls)."""
    if "env_file" not in app:
        app["env_file"] = env_example(app.get("root"))[0]  # check says the app was started with its variables
    if app.get("kind") == "django":
        code, out, err = _run([py, "-c", DJANGO_PROJECT_SCRIPT, app["root"], app["settings"]], 90, cwd=app["root"],
                              env=_app_env(work, label, app["root"], app.get("env")))
        if "@@JSON@@" not in out:
            return {"failures": [], "inconclusive": [f"your Django project not checked: {(err or out).strip()[-160:] or 'no output'}"]}
        return _app_result(json.loads(out.split("@@JSON@@", 1)[1]), owner, "Django project", had)
    return _flask_app(py, app, work, owner, label, had)


def _flask_app(py: str, app: dict, work: Path, owner: dict, label: str, had: set | None = None) -> dict:
    # Start the project's Flask app in the step's venv. A failure inside an installed package is that package's; one in
    # the app's own code that names a package (cannot import name 'X' from 'werkzeug') or a removed standard module is
    # the step's; configuration, database and missing-module errors are "not checked".
    code, out, err = _run([py, "-c", FLASK_APP_SCRIPT, app["root"], json.dumps(app["candidates"])], 90,
                          cwd=app["root"], env=_app_env(work, label, app["root"], app.get("env")))
    if "@@JSON@@" not in out:
        return {"failures": [], "inconclusive": [f"your Flask app not checked: {(err or out).strip()[-160:] or 'no output'}"]}
    return _app_result(json.loads(out.split("@@JSON@@", 1)[1]), owner, "Flask app", had)


def _needs_env(t: dict) -> str | None:
    """The environment variable an app's start failed without (bookwyrm-social/bookwyrm's settings read DOMAIN):
    os.environ[...] (a KeyError raised in os.py), django-environ's ImproperlyConfigured "Set the X environment variable",
    environs' EnvError, python-decouple's UndefinedValueError. None for any other failure."""
    err = t.get("error") or ""
    for pat in (r"Set the (\w+) environment variable", r'Environment variable "(\w+)" not set',
                r"(\w+) not found\. Declare it as envvar"):
        m = re.search(pat, err)
        if m:
            return m.group(1)
    m = re.match(r"KeyError: '(\w+)'", err)
    if m and re.search(r'File "[^"]*/os\.py", line \d+, in __getitem__', t.get("traceback") or ""):
        return m.group(1)
    return None


def _shown(app: dict | None) -> dict | None:
    """The app as verify reports it: the names of the variables given with --env, never their values."""
    if not app or "env" not in app:
        return app
    return {**{k: v for k, v in app.items() if k != "env"}, "env_given": sorted(app["env"])}


def _app_result(data: dict, owner: dict, what: str, had: set | None = None) -> dict:
    """The app check's failures, and what it couldn't check. `had`: the modules the stack as it is installed (step 0),
    when known. A module the step doesn't install at all, which the stack as it is didn't have either, is something
    the app's start needs from outside the requirements (feldroy/everycheese's config.settings.local imports
    debug_toolbar, a development-only pin): verify couldn't start the app, never a failure of the stack or the step."""
    failures, inconclusive, absent, config = [], [], [], []
    for t in data["tried"]:
        t = _unchain(t)
        f = {"module": f"your app ({t['module']}, {t['stage']})", "kind": t["kind"], "error": t["error"],
             "traceback": t["traceback"]}
        gone = t.get("absent")
        frames = re.findall(r'File "([^"]+)"', t["traceback"])
        if gone and gone not in REMOVED_STDLIB and gone not in ("pkg_resources", "six") and (had is None or gone not in had):
            absent.append(gone)
            # the import statement is a package's own line (Flask 0.10.1's `from urlparse import quote`), not the app's
            # nor one a package makes for it (Django importing INSTALLED_APPS: `import_module(entry)`): name the package
            last = list(re.finditer(r'File "([^"]+)", line \d+, in [^\n]*\n([^\n]*)', t["traceback"]))
            who = _importer(f, owner) if last and "site-packages" in last[-1].group(1) and re.match(
                rf"\s*(from\s+{re.escape(gone)}[\s.]|import\s+{re.escape(gone)}\b)", last[-1].group(2)) else None
            inconclusive.append(f"your app ({t['module']}, {t['stage']}): " + (f"{who} imports {gone}" if who else
                                f"imports {gone}") + ", which the requirements verify installed don't provide")
            continue
        importer = _importer(f, owner)
        # the failing line is the app's own (veryacademy's views: `from django.utils.encoding import force_text`): the
        # last package frame is only Django importing its urls, so the failure is the app's, the provider Django's
        if frames and "site-packages" not in frames[-1] and "/lib/python3" not in frames[-1] and not frames[-1].startswith("<"):
            importer = None
        prov = _provider(f, owner, importer or "")
        named = re.search(r"No module named '([\w.]+)'", t["error"])
        if t["kind"] == "SystemCheckError":  # Django's checks found errors: in the app as it runs with this step
            failures.append({"package": "your app", "imported": "your app", "version": "", **f, "provider": "django"})
            continue
        # a setting the app didn't get, passed on as None ('NoneType' object has no attribute '_instantiate_plugins':
        # SQLAlchemy given no database URL), fails inside a package without being that package's failure
        unset = "'NoneType' object" in t["error"] or "NoneType" in t["error"] and t["kind"] == "TypeError"
        if importer and t["kind"] not in INCONCLUSIVE and not unset:
            failures.append({"package": importer, "imported": importer, "version": "", **f,
                             "provider": _provider(f, owner, importer)})
        elif not importer and t["kind"] not in INCONCLUSIVE and not unset and prov and prov != "python":
            failures.append({"package": "your app", "imported": "your app", "version": "", **f, "provider": prov})
        elif not importer and named and named.group(1).split(".")[0] in REMOVED_STDLIB:
            failures.append({"package": "your app", "imported": "your app", "version": "", **f, "provider": "python"})
        else:
            var = _needs_env(t)
            inconclusive.append(f"your app ({t['module']}, {t['stage']}): {t['error'][:120]}"
                                + (f": the app needs {var} set: re-run with --env {var}=…" if var else ""))
            if t["kind"] in STEP_CONFIG and not unset:
                config.append({"package": importer or "your app", "imported": importer or "your app", "version": "",
                               **f, "provider": None})
    if data["app"] is None and not data["tried"]:
        inconclusive.append(f"your {what} not checked: no module it tried makes one")
    stand_in = (data["app"] or {}).get("db_stand_in")
    if stand_in:
        db = "PostgreSQL" if re.search(r"\b(ARRAY|JSONB|HSTORE|INET|CIDR|TSVECTOR|UUID|INTERVAL|ENUM)\b", stand_in) \
            else "its own database"
        inconclusive.append(f"your app ({data['app']['module']}, db.create_all()): not checked (needs {db}): SQLite, "
                            f"verify's stand-in database, can't create its tables ({stand_in})")
    partial = data["app"] is not None and data["app"].get("kind") == "django" and not data["app"].get("complete")
    return {"app": data["app"], "failures": failures, "inconclusive": inconclusive if data["app"] is None or failures
            or data["app"].get("db_failed") or partial else [], "absent": absent, "config": config}


# Django apps, checked the way a project uses them: every pinned package with an apps.py or models.py (allauth.account,
# rest_framework.authtoken, rest_auth) in INSTALLED_APPS of a minimal project, django.setup(), then each app's models,
# urls and views imported. justdjango/django-react-ecommerce: rest_auth imports fine on Django 4.0, its urls don't
# (from django.conf.urls import url).
DJANGO_SCRIPT = r'''
import importlib, importlib.metadata as md, importlib.util, json, os, sys, traceback
names, settings_dir, drop = json.loads(sys.argv[1]), sys.argv[2], set(json.loads(sys.argv[3]))
SKIP = {"tests", "test", "testing", "docs", "examples", "migrations", "management", "templatetags", "locale", "static",
        "templates", "fixtures", "contrib"}
apps = []
for name in names:
    if name.lower() == "django":
        continue
    try:
        dist = md.distribution(name)
    except md.PackageNotFoundError:
        continue
    tops = [t for t in (dist.read_text("top_level.txt") or "").split() if t.isidentifier() and not t.startswith("_")]
    if not tops:
        tops = sorted({str(f).split("/")[0] for f in dist.files or [] if "/" in str(f)
                       and not str(f).split("/")[0].endswith((".dist-info", ".egg-info", ".data")) and str(f).split("/")[0].isidentifier()})
    for top in tops:
        spec = importlib.util.find_spec(top)
        if not spec or not spec.submodule_search_locations:
            continue
        base = list(spec.submodule_search_locations)[0]
        cands = [(top, base)] + [(f"{top}.{d}", os.path.join(base, d)) for d in sorted(os.listdir(base))
                                 if os.path.isdir(os.path.join(base, d)) and d.isidentifier() and d not in SKIP]
        djangoish = "django" in name.lower() or name.lower().startswith(("drf", "dj-")) or \
            any("django" in r.lower().split(";")[0] for r in dist.requires or [])
        for mod, path in cands:  # an app: apps.py, or models.py in a package built for Django (not requests.models)
            if mod not in drop and (os.path.exists(os.path.join(path, "apps.py")) or
                                    (djangoish and os.path.exists(os.path.join(path, "models.py")))):
                apps.append((mod, name, path))
contrib = ["django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes", "django.contrib.sessions",
           "django.contrib.messages", "django.contrib.staticfiles", "django.contrib.sites"]
with open(os.path.join(settings_dir, "lockstep_deep_settings.py"), "w") as fh:
    fh.write(f"""SECRET_KEY = "lockstep-verify"
DEBUG = True
INSTALLED_APPS = {contrib + [a[0] for a in apps]!r}
MIDDLEWARE = ["django.contrib.sessions.middleware.SessionMiddleware",
              "django.contrib.auth.middleware.AuthenticationMiddleware",
              "django.contrib.messages.middleware.MessageMiddleware"]
DATABASES = {{"default": {{"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}}}
ROOT_URLCONF = "lockstep_deep_urls"
TEMPLATES = [{{"BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [], "APP_DIRS": True,
              "OPTIONS": {{"context_processors": ["django.template.context_processors.request",
                                                  "django.contrib.auth.context_processors.auth",
                                                  "django.contrib.messages.context_processors.messages"]}}}}]
SITE_ID = 1
USE_TZ = True
STATIC_URL = "/static/"
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
""")
with open(os.path.join(settings_dir, "lockstep_deep_urls.py"), "w") as fh:
    fh.write("urlpatterns = []\n")
sys.path.insert(0, settings_dir)
os.environ["DJANGO_SETTINGS_MODULE"] = "lockstep_deep_settings"
out = {"apps": [a[0] for a in apps], "setup": None, "failed": [], "imported": []}
try:
    import django
    django.setup()
except BaseException as e:
    out["setup"] = {"error": f"{type(e).__name__}: {e}"[:400], "kind": type(e).__name__,
                    "traceback": traceback.format_exc()[-3000:]}
    print("@@JSON@@" + json.dumps(out))
    sys.exit(0)
for mod, dist, path in apps:
    for sub in ("models", "urls", "views"):
        if not (os.path.exists(os.path.join(path, sub + ".py")) or os.path.isdir(os.path.join(path, sub))):
            continue
        try:
            importlib.import_module(f"{mod}.{sub}")
            out["imported"].append(f"{mod}.{sub}")
        except BaseException as e:
            out["failed"].append({"dist": dist, "module": f"{mod}.{sub}", "kind": type(e).__name__,
                                  "error": f"{type(e).__name__}: {e}"[:400], "traceback": traceback.format_exc()[-3000:]})
# then Django's system checks on this project, as manage.py check runs them: what Django and the pinned apps check of
# their models, admin and settings. Errors only (warnings don't stop manage.py check)
try:
    from django.core import checks as dj_checks
    out["checks"] = [f"{m.id}: {m.msg}"[:200] for m in dj_checks.run_checks() if m.level >= dj_checks.ERROR]
except BaseException as e:
    out["checks_error"] = f"{type(e).__name__}: {e}"[:200]
print("@@JSON@@" + json.dumps(out))
'''

DJANGO_SETTINGS = """SECRET_KEY = "lockstep-verify"
INSTALLED_APPS = ["django.contrib.contenttypes", "django.contrib.auth"]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
USE_TZ = True
"""
# A source build that fails on one of these failed because of the step's Python, not this machine (pg_config, a compiler)
PYTHON_CAUSES = ("No module named 'distutils'", "No module named 'imp'", "No module named 'asynchat'",
                 "No module named 'asyncore'", "module 'collections' has no attribute", "SafeConfigParser",
                 "cannot import name 'html5lib'", "'_PyLong_AsByteArray'", "Py_UNICODE", "use_2to3 is invalid",
                 # setuptools before 58, which use_2to3 needs, doesn't run on Python 3.12 (pkgutil.ImpImporter)
                 "'ImpImporter'")
# ...and these because this machine lacks a system library or a compiler: not a fact about the versions
MACHINE_CAUSES = ("pg_config", "command 'gcc' failed", "No such file or directory: 'gcc'", "fatal error:",
                  "mysql_config", "pkg-config", "libpq-fe.h", "Microsoft Visual C++", "Unable to locate a Java", "cargo", "rustc",
                  # Pillow from source wants zlib and libjpeg headers; lxml, libxml2 and libxslt
                  "required dependency when compiling Pillow", "headers or library files could not be found",
                  "development packages are installed", "libxml2", "xslt-config",
                  # an archive uv can't unpack (pypdf2 1.26.0): the tool's limit here, not the stack's failure
                  "Invalid tar file", "Failed to extract archive")
SOURCE_BUILD = "a source build"  # failed here, with no wheel for this machine and no known cause in the step's Python
# how a cause reads in a report ("lxml 6.2.1 (no libxml2 or libxslt headers here: ...)")
MACHINE_SAID = {SOURCE_BUILD: "its source build failed here",
                "development packages are installed": "no libxml2 or libxslt headers", "libxml2": "no libxml2 headers",
                "xslt-config": "no libxslt headers", "fatal error:": "a C header is missing",
                "headers or library files could not be found": "no zlib or libjpeg headers",
                "required dependency when compiling Pillow": "no zlib or libjpeg headers"}
PREBUILT = {"psycopg2": "psycopg2-binary"}  # a package's prebuilt twin: same code, same module, wheels everywhere
OLD_SETUPTOOLS = "setuptools<60"  # the build backend old sdists still build with (django-allauth 0.41-0.43)
NO_2TO3 = "setuptools<58"  # the last setuptools with use_2to3, which old sdists' setup.py pass (feedparser 5.2.1)
# in verify venvs below Python 3.12, as python images have one (with pkg_resources): python:3.9-3.11 images shipped
# setuptools 57-65, whose pkg_resources still reads old metadata like Celery 5.0's "pytz (>dev)"; 66 dropped that,
# and flaskbb/flaskbb's app then failed at import on this machine, not in a deploy
ENV_SETUPTOOLS = "setuptools<66"
# Not a version problem: the module wants a configured app, a server or credentials
INCONCLUSIVE = {"ImproperlyConfigured", "AppRegistryNotReady", "OperationalError", "ConnectionError",
                "ConnectionRefusedError", "KeyError", "OSError", "SystemExit", "RuntimeError",
                "EnvError",  # environs: an environment variable the app reads isn't set here
                "UndefinedValueError",  # python-decouple: the same
                "EnvValidationError",  # environs' newer name for it (bookwyrm-social/bookwyrm: DOMAIN)
                # Werkzeug's import_string: the module the app's config names didn't import here (flaskSaaS's
                # app.config, a symlink verify once dropped), the app's own setup, not Werkzeug's failure
                "ImportStringError"}
# Of those, the ones a package can raise because it changed, with the same settings and environment (django-allauth
# 0.56 raises ImproperlyConfigured until settings.MIDDLEWARE has its AccountMiddleware; Flask-SQLAlchemy 3.0 a
# RuntimeError outside an app context): where the step before started the app, they are the step's (verify())
STEP_CONFIG = {"ImproperlyConfigured", "AppRegistryNotReady", "RuntimeError"}


def _norm(name: str) -> str:
    return name.lower().replace("_", "-").replace(".", "-")


def _names(lines: list[str]) -> list[str]:
    out = []
    for line in lines:
        try:
            out.append(Requirement(line).name)
        except InvalidRequirement:
            continue
    return out


def _run(cmd: list[str], timeout: float, **kw) -> tuple[int, str, str]:
    # the step's venv sees only what verify installed: a PYTHONPATH set where lockstep runs (the claim sweep's runner
    # sets one) put lockstep's own checkout on the app's path, and lockstep 0.1.0 among the step's packages
    kw["env"] = {k: v for k, v in (kw.get("env") or os.environ).items() if k not in ("PYTHONPATH", "PYTHONHOME")}
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)
        return res.returncode, res.stdout, res.stderr
    except subprocess.TimeoutExpired:
        return 124, "", f"timed out after {timeout:.0f} s"
    except OSError as exc:
        return 127, "", str(exc)


def _said(err: str, lines: int = 4, width: int = 400) -> str:
    """The last lines of a failed install as one line: no traceback frames, file paths or uv's hints, and cut between
    lines, never inside one (bootcamp's Fix line printed 'File "/home/…/uv-py3.8/builds-v0/.tmp…/Dependencies.py",
    line 1297, in cythonize_one' and uv's hint, and a cut from the left once began mid-path: 'athons/02e0…')."""
    raw = [x.rstrip() for x in err.strip().splitlines() if x.strip()]
    kept = []
    for k, x in enumerate(raw):
        s = x.strip().lstrip("×├╰│─▶ ")  # uv's tree of causes
        if not s or s.startswith(('File "', "hint:", "help:", "Traceback (most recent call last)")) or \
                set(s) <= set("^~ ") or (k and raw[k - 1].strip().startswith('File "')):
            continue  # a traceback frame and its source line, a caret line, uv's advice
        kept.append(re.sub(r"(?<![\w.])/(?:[^\s/'\"]+/)+", "", s))  # /tmp/x/venv/lib/a.py -> a.py
    out: list[str] = []
    for s in reversed(kept[-lines:]):
        if out and len(" / ".join([s] + out)) > width:
            break
        out.insert(0, s if len(s) <= width else s[:width - 1] + "…")
    return " / ".join(out)


def _cause_said(cause: str, gone: bool = False) -> str:
    """A build failure's cause in the step's Python, as check says it: "No module named 'imp' (gone in this Python)";
    gone: as a reason in brackets ("No module named 'imp' is gone")."""
    if "use_2to3" in cause:
        return "its setup.py uses use_2to3, which setuptools 58 removed" if gone else f"{cause} (setuptools 58 removed it)"
    if cause.startswith("no wheel for Python"):
        return cause
    return f"{cause} is gone" if gone else f"{cause} (gone in this Python)"


_WHEELS: dict[tuple[str, str], list[str] | None] = {}


def _wheel_files(pkg: str, ver: str) -> list[str] | None:
    """The wheel files PyPI has for pkg==ver (None when PyPI couldn't be read)."""
    if (pkg, ver) not in _WHEELS:
        import urllib.request
        try:
            with urllib.request.urlopen(f"https://pypi.org/pypi/{pkg}/{ver}/json", timeout=20) as resp:
                _WHEELS[(pkg, ver)] = [f["filename"] for f in json.loads(resp.read()).get("urls", [])
                                       if f["filename"].endswith(".whl")]
        except Exception:
            return None
    return _WHEELS[(pkg, ver)]


def _no_wheel_for_python(pkg: str, ver: str, python: str, files: list[str] | None = None) -> str | None:
    """Why pkg==ver can't install on this Python anywhere: PyPI has CPython wheels for other Pythons and none for this
    one, on any platform, nor a pure-Python one ("no wheel for Python 3.12 on any platform; its wheels are for Python
    3.6–3.11"). None otherwise."""
    files = _wheel_files(pkg, ver) if files is None else files
    if not files or any(f.endswith("-none-any.whl") or "abi3" in f or "-py3-" in f or "py2.py3" in f for f in files):
        return None
    tag = "cp" + "".join(python.split(".")[:2])
    if any(f"-{tag}-" in f for f in files):
        return None
    minors = sorted({int(m.group(1)) for f in files for m in [re.search(r"-cp3(\d+)-", f)] if m})
    if not minors:
        return None
    seen = f"3.{minors[0]}" + (f"–3.{minors[-1]}" if len(minors) > 1 else "")
    return f"no wheel for Python {'.'.join(python.split('.')[:2])} on any platform; its wheels are for Python {seen}"


def _wheels_elsewhere(pkg: str, ver: str, python: str) -> bool:
    """Does PyPI have wheels of pkg==ver for x86_64 Linux at this Python, and none for this machine's platform?"""
    files = _wheel_files(pkg, ver)
    if files is None:
        return False
    tag = "cp" + "".join(python.split(".")[:2])
    arch, system = platform.machine().lower(), platform.system().lower()
    arches = {arch, {"aarch64": "arm64", "arm64": "aarch64"}.get(arch, arch)}

    def for_python(f: str) -> bool:
        return f"-{tag}-" in f or "abi3" in f or "-py3-" in f or "py2.py3" in f

    # a wheel this machine can install: this Python, this OS and architecture. gevent 24.2.1 has aarch64 wheels for
    # Python 3.10+ and a macOS universal2 one for 3.8, none for 3.8 on Linux aarch64: vitorfs/bootcamp read "14 fail"
    # where its source build failed here, and a server installs the x86_64 wheel
    def for_here(f: str) -> bool:
        f = f.lower()
        if system == "darwin":
            return "macosx" in f and ("universal2" in f or any(a in f for a in arches))
        return system in f and "musllinux" not in f and any(a in f for a in arches)
    here = [f for f in files if f.endswith("-none-any.whl") or (for_here(f) and for_python(f))]
    x86 = [f for f in files if "x86_64" in f and "manylinux" in f and for_python(f)]
    return bool(x86) and not here


def check_step(uv: str, lines: list[str], python: str, work: Path, label: str, timeout: float = 240,
               lock_only: set[str] | None = None, app: dict | None = None, had: set | None = None,
               probe: dict | None = None) -> dict:
    """Make a venv with `python`, install `lines`, import every pinned package. Returns
    {status: ok | fails | install-failed | unchecked, detail, failures: [...], imported: n}. `had`: the modules the
    stack as it is installed (step 0), when known; `probe` gets this step's ("owner": its installed modules)."""
    names = _names(lines)
    if not names:
        return {"status": "unchecked", "detail": "no Python packages"}
    venv = work / f"venv-{label}"
    shutil.rmtree(venv, ignore_errors=True)
    code, _, err = _run([uv, "venv", "--quiet", "--python", python, str(venv)], 180)
    if code != 0:
        why = "there is no uv download of it, and none is installed" if "No interpreter found" in err or "found for Python" in err \
            else err.strip().splitlines()[-1][:160] if err.strip() else "unknown error"
        return {"status": "unchecked", "detail": f"uv can't provide Python {python} here ({why})"}
    py = str(venv / "bin" / "python")
    t0 = time.monotonic()
    build_old: str | None = None  # an older setuptools, as a build constraint, retried for old sdists' setup.py
    skipped: list[str] = []       # packages this machine can't build: left out, named, and the rest still checked
    substituted: list[str] = []   # the same code prebuilt in its place (psycopg2 -> psycopg2-binary), named
    python_fail = None            # a package whose build fails because of this Python: a real finding
    todo = list(lines)
    # what a fresh python image gives an app: a setuptools (old apps import pkg_resources) up to Python 3.11, none from
    # 3.12 (its shim would hide distutils' removal: greyli/albumy's flask-moment 0.9 fails there, and CI saw it)
    py_minor = tuple(int(x) for x in python.split(".")[:2]) if re.match(r"^\d+\.\d+", python) else (3, 12)
    base = [] if py_minor >= (3, 12) or any(_norm(Requirement(x).name) == "setuptools" for x in todo) else [ENV_SETUPTOOLS]
    from .project import materialize, shown
    for _ in range(6):
        req = work / f"requirements-{label}.txt"
        use, where, why = materialize(todo + base)  # -e . (the project itself): a copy of its code
        if why:
            return {"status": "unchecked", "detail": why, "here": True}
        req.write_text("\n".join(use) + "\n")
        # a uv cache per Python: a wheel uv built from an old sdist under Python 3.8 (pathtools 0.1.2, py3-none-any)
        # would install under 3.12 too, where a fresh deploy has to build it, and its setup.py imports the removed imp
        # kept between runs (downloads are the slow part), one per Python, never shared across Pythons
        from .pins import CACHE
        cache = CACHE.parent / f"uv-py{python}"
        build_args = ["--build-constraint", str(work / "build-constraint.txt")] if build_old else []
        code, _, err = _run([uv, "pip", "install", "--quiet", "--python", py, "-r", str(req)] + build_args, timeout,
                            env={**os.environ, "UV_CACHE_DIR": str(cache)})
        if code == 0:
            break
        err = shown(err, where)
        older = _older_setuptools(err, build_old)
        if older:
            (work / "build-constraint.txt").write_text(older + "\n")
            build_old = older
            continue
        if code == 124:  # this machine was too slow, not the step at fault: not checked, never a failure
            return {"status": "unchecked", "detail": f"the install took longer than {timeout:.0f} s on this machine"}
        # a pin found only in a lock file (perhaps a stale one) never blocks a step: install without it
        stale = [x for x in todo if lock_only and _norm(Requirement(x).name) in lock_only
                 and re.search(rf"\b{re.escape(Requirement(x).name)}\b", err, re.I)]
        if "No solution found" in err and stale:
            skipped += [f"{x} (only in a lock file; it conflicts with the rest)" for x in stale]
            todo = [x for x in todo if x not in stale]
            continue
        from .pins import not_on_pypi
        gone = not_on_pypi(err, todo) if "No solution found" in err else []
        if gone:  # simple-login/app's sl-pgp, from its own find-links: "doesn't install on this machine" at every step
            skipped += [f"{n} (not on PyPI, where verify installs from; not checked)" for n in gone]
            todo = [x for x in todo if _norm(Requirement(x).name) not in gone]
            if not todo:
                break
            continue
        if "No solution found" in err and base and "setuptools" in err:
            base = []  # a package here needs a newer setuptools than the image's: install the one it needs
            continue
        url = re.search(r"`([A-Za-z0-9][\w.\-]*) @ ([^`]+)`", err)
        if url and any(_norm(Requirement(x).name) == _norm(url.group(1)) for x in todo):
            # a requirement installed from a URL that doesn't install here (a dead git:// host, a branch gone): not a
            # version the plan moves, so left out and named, and the rest of the step checked (centerofci/mathesar's
            # git+git:// requirement failed all 14 of its steps)
            skipped.append(f"{_norm(url.group(1))} (from {url.group(2).split('@')[0]}, which didn't install here: "
                           f"{_said(err, 1, 140)})")
            todo = [x for x in todo if _norm(Requirement(x).name) != _norm(url.group(1))]
            if not todo:
                break
            continue
        m = re.search(r"Failed to (?:build|download|prepare distributions?)[^`]*`([^`]+)`", err)
        pkg, ver = (m.group(1).split("==") + [""])[:2] if m else (None, None)
        cause = next((c for c in PYTHON_CAUSES if c in err), None)
        machine = None if cause else next((c for c in MACHINE_CAUSES if c in err), None)
        if pkg and ver and not cause and not machine and "Failed to build" in err:
            # greenlet 1.1.3 on Python 3.12: wheels for 3.6-3.11 and none for 3.12 on any platform, and the source build
            # fails. Not this machine's limit (DjangoBlog read "doesn't build on this machine"): the release predates
            # this Python, so the step's
            cause = _no_wheel_for_python(pkg, ver, python)
        if pkg and ver and not cause and not machine and _wheels_elsewhere(pkg, ver, python):
            # opencv-python 4.4, numpy 1.17 on an ARM machine: PyPI has x86_64 wheels a server installs, none for this
            # platform, and the source build fails here: this machine's limit, not the step's
            machine = f"no wheel for {platform.machine()} (PyPI has x86_64 wheels)"
        elif pkg and ver and not cause and not machine and "Failed to build" in err:
            # no wheel this machine can install, and the source build failed here for no reason known to be the
            # step's Python: a server may have the wheel, or what the build needs. Not checked, never the step failing
            machine = SOURCE_BUILD
        if pkg and cause and python_fail is None:
            python_fail = {"package": _norm(pkg), "version": ver, "python_cause": cause,
                           "detail": f"{pkg} {ver} doesn't build: {_cause_said(cause)}"}
        if not pkg or not (cause or machine):
            return {"status": "install-failed", "package": _norm(pkg) if pkg else None, "version": ver,
                    "python_cause": None, "detail": (f"{pkg} {ver} doesn't build: " if pkg else "") + _said(err),
                    "seconds": time.monotonic() - t0}
        if pkg and cause and _norm(pkg) not in {_norm(Requirement(x).name) for x in todo}:
            break  # a dependency of a pin (pathtools under watchdog 0.10) that this Python can't build: report it
        alt = PREBUILT.get(_norm(pkg)) if pkg and machine and ver else None
        if alt and not any(_norm(Requirement(x).name) == alt for x in todo):
            # psycopg2 from source needs pg_config; psycopg2-binary is the same code prebuilt, the same module: without
            # it a Django app can't load its database driver, and its own code goes unchecked
            substituted.append(f"{pkg} {ver} as {alt} {ver} ({machine}: no wheel of {pkg} here; the same code prebuilt)")
            todo = [x for x in todo if _norm(Requirement(x).name) != _norm(pkg)] + [f"{alt}=={ver}"]
            continue
        if pkg and machine and _norm(pkg) not in {_norm(Requirement(x).name) for x in todo}:
            # a dependency of a pin, not a pin: leaving it out changes nothing, uv pulls it in again (babybuddy's
            # lxml 6.2.1 on Python 3.8 here: six tries, then "too many packages this machine can't build")
            return {"status": "unchecked", "skipped": skipped, "seconds": time.monotonic() - t0,
                    "detail": f"{pkg} {ver}, which a pin here needs, doesn't build on this machine "
                              f"({MACHINE_SAID.get(machine, machine)}, and no wheel for this platform)"}
        # leave that one out and install the rest (a prebuilt twin with no wheel here either: not installed after all)
        twin = [x for x in substituted if pkg and x.split(" as ")[-1].startswith(f"{_norm(pkg)} ")]
        substituted[:] = [x for x in substituted if x not in twin]
        skipped.append((f"{twin[0].split(' as ')[0]} (nor {pkg}, its prebuilt twin)" if twin else f"{pkg} {ver}") + ("" if cause else " (uv can't unpack its archive)" if "archive" in machine or "tar" in machine
                                         else f" ({MACHINE_SAID.get(machine, machine)}: no wheel here and this machine can't build it)"))
        todo = [x for x in todo if _norm(Requirement(x).name) != _norm(pkg)] if pkg else todo
        if not todo:
            break
    else:
        if python_fail:  # one the step's Python can't build, among others: the step's (djangopackages at Python 3.12:
            # feedparser 5.2.1 needs distutils even with setuptools<58; check said "this machine can't build")
            return {"status": "install-failed", **python_fail, "skipped": skipped, "seconds": time.monotonic() - t0}
        return {"status": "unchecked", "detail": "too many packages this machine can't build: " + "; ".join(skipped)}
    if python_fail:
        return {"status": "install-failed", **python_fail, "skipped": skipped, "seconds": time.monotonic() - t0}
    names = _names(todo)
    settings = work / "settings"
    settings.mkdir(exist_ok=True)
    (settings / "lockstep_verify_settings.py").write_text(DJANGO_SETTINGS)
    code, out, err = _run([py, "-c", IMPORT_SCRIPT, json.dumps(names), str(settings)], 120, cwd=str(work))
    if code == 124:
        return {"status": "unchecked", "detail": "importing took longer than 120 s on this machine"}
    if "@@JSON@@" not in out:
        return {"status": "unchecked", "detail": f"the import check itself failed: {(err or out).strip()[-300:]}"}
    data = json.loads(out.split("@@JSON@@", 1)[1])
    failures, imported, inconclusive = [], 0, []
    from .project import PROJECT_URL
    own = {_norm(Requirement(x).name) for x in todo if PROJECT_URL in x}
    for name, res in data["dists"].items():
        if res.get("missing"):
            continue
        imported += len(res["modules"]) - len(res["failed"])
        for f in map(_unchain, res["failed"]):
            if f["kind"] in INCONCLUSIVE:
                inconclusive.append(f"{name} ({f['module']}): {f['error'][:120]}")
                continue
            app_mod = _app_module(f, where) if _norm(name) in own else None
            if app_mod:  # hjlarry/flask-shop's -e ./plugin_example imports flaskshop, which only the app's folder has
                inconclusive.append(f"{name} ({f['module']}): imports your app's own code ({app_mod}), so it is checked "
                                    "with your app, not on its own")
                continue
            importer = _importer(f, data["owner"]) or _norm(name)  # import flask_wtf can fail in Flask's code
            failures.append({"package": importer, "imported": _norm(name), "version": res["version"], **f,
                             "provider": _provider(f, data["owner"], importer)})
    deep = _django_apps(py, names, settings, work, data["owner"]) if any(n.lower() == "django" for n in names) else None
    if deep:
        imported += deep["imported"]
        inconclusive += deep["inconclusive"]
        seen = {(f["imported"], f["module"]) for f in failures}
        failures += [f for f in deep["failures"] if (f["imported"], f["module"]) not in seen]
    # a pin this machine couldn't build, left out, that uv installed anyway at another version as another pin's
    # dependency (privacyidea v3.3: cryptography 2.8 has no aarch64 wheel; pyOpenSSL 19.1.0 then got cryptography 46
    # and failed with it): what runs with that stand-in says nothing about the step
    stand_in = {}
    for x in skipped:
        bits = x.split(" ")
        n = _norm(bits[0])
        if len(bits) > 1 and n in data.get("versions", {}) and data["versions"][n] != bits[1]:
            stand_in[n] = (bits[1], data["versions"][n])
    keep = []
    for f in failures:
        why = _not_here(f, data["owner"], skipped) or _with_stand_in(f, stand_in, data)
        if why:
            inconclusive.append(f"{f.get('imported') or f['package']} ({f['module']}): {why}")
        else:
            keep.append(f)
    failures = keep
    lower = {n.lower() for n in names}
    if probe is not None:
        probe["owner"] = set(data["owner"])
    started = _app_check(py, app, work, data["owner"], label, had) if app and (
        app.get("candidates") and "flask" in lower or app.get("settings") and "django" in lower) else None
    dev_installed = []
    if started and not started.get("app") and started.get("absent") and app.get("kind") == "django":
        # the settings module manage.py names imports what the requirements don't install (feldroy/everycheese's
        # config.settings.local: debug_toolbar, from requirements/local.txt): the project's other settings modules
        # whose imports are installed, deploy-like first, then test or CI ones. The first that starts the app is kept
        # for every later step, so each step is checked the same way.
        for alt in [m for m in app.get("alternatives") or [] if m != app["settings"]][:4]:
            again = _app_check(py, {**app, "settings": alt}, work, data["owner"], label + "-alt", had)
            if again.get("app"):
                app["instead_of"] = {"settings": app["settings"], "absent": started["absent"]}
                app["settings"] = alt
                started = again
                break
    if started and not started.get("app") and app.get("dev_pins"):
        # the plan set a package aside as development-only, but the app imports it when it starts (veryacademy's urls:
        # `import debug_toolbar`, unconditionally): install the project's own pin of it, and start the app once more
        missing = set(started.get("absent") or []) | {
            m.group(1).split(".")[0] for x in started["inconclusive"]
            for m in [re.search(r"No module named '([\w.]+)'", x)] if m and x.startswith("your app")}
        want = [pin for name, pin in app["dev_pins"].items() for mod in missing
                if _norm(name).replace("-", "_").endswith(mod.lower())]
        if want:
            from .pins import CACHE
            code, _, _ = _run([uv, "pip", "install", "--quiet", "--python", py] + want, timeout,
                              env={**os.environ, "UV_CACHE_DIR": str(CACHE.parent / f"uv-py{python}")})
            if code == 0:
                again = _app_check(py, app, work, data["owner"], label + "-dev", had)
                dev_installed = want
                started = again
    if started and started.get("app"):
        failures, moved = _circular(failures)
        inconclusive += moved
    elif app is not None:  # the app didn't start here (milesmcc/shynet's step 0: psycopg2 couldn't be built here)
        failures, moved = _circular(failures, started=False)
        inconclusive += moved
    if started:
        imported += 1 if started.get("app") else 0
        inconclusive += started["inconclusive"]
        for f in started["failures"]:  # the app's database driver, which this machine couldn't build: not checked
            why = _not_here(f, data["owner"], skipped, optional=False) or _with_stand_in(f, stand_in, data)
            if why:  # "your app (...): ...", so the summary gives it as the reason the app wasn't started
                inconclusive.append(f"{f['module']}: {why}" if str(f.get("module", "")).startswith("your app")
                                    else f"{f.get('imported') or f['package']} ({f['module']}): {why}")
            else:
                failures.append(f)
    return {"status": "fails" if failures else "ok", "failures": failures, "imported": imported, "skipped": skipped,
            "substituted": substituted, "dev_installed": dev_installed,
            "smoke": _smoke(names, failures, skipped, inconclusive, deep),
            "build_constraint": build_old,
            "inconclusive": inconclusive, "versions": data.get("versions", {}), "seconds": time.monotonic() - t0,
            "django_apps": deep and deep["apps"], "app_started": started and started.get("app"),
            "app_config": (started.get("config") or []) if started and not started.get("app") else []}


def _smoke(names: list[str], failures: list, skipped: list, inconclusive: list[str], deep: dict | None) -> dict:
    """A weaker check than starting the app, recorded per step and no longer a level of check's: "smoke-checked" was
    measured in the eighth claim sweep and dropped (where it passed and the app's own check ran, the app failed at 9 of
    60 deploys: the app's own code using what the step removed, distutils, force_text, ugettext_lazy). Every pin
    installed (none left out) and every package imported, with nothing inconclusive about those imports; for Django,
    also the pinned apps set up in a minimal project (models, urls and views imported) and Django's system checks
    passing on it. For other apps (Flask) that is the imports alone, a weaker check still. What the app's own start
    found is not part of it: the claim sweep compares the two where both ran."""
    django = any(n.lower() == "django" for n in names)
    kind = "django" if django else "imports"
    # a module that needs a configured app is a gap (feldroy/everycheese: django-allauth 0.63 raises ImproperlyConfigured
    # in the minimal project, and the app then fails the same way, wanting AccountMiddleware); an optional part needing
    # what its package doesn't install (allauth.mfa: qrcode) says nothing about the step
    gaps = [x for x in inconclusive if not x.startswith("your app") and "an optional part:" not in x]
    # the app's own start is judged apart: the claim sweep counts steps where this passed and the app then failed
    mine = [f for f in failures if not str(f.get("module", "")).startswith("your app")]
    why = (f"{mine[0].get('imported') or mine[0].get('package')} failed" if mine
           else f"{len(skipped)} pin{'s' if len(skipped) != 1 else ''} left out here" if skipped
           else gaps[0][:160] if gaps else None)
    if why is None and django:
        if not deep or deep.get("checks") is None:
            why = "Django's system checks didn't run on the minimal project" + (
                f" ({deep['checks_error']})" if deep and deep.get("checks_error") else "")
        elif deep["checks"]:
            why = "Django's system checks: " + deep["checks"][0]
    return {"kind": kind, "passed": why is None, **({"why": why} if why else {}),
            **({"apps": len(deep.get("apps") or [])} if deep else {})}


# a package's import name where it differs from the distribution's (mysqlclient: MySQLdb)
MODULE_OF = {"mysqlclient": "mysqldb", "psycopg2-binary": "psycopg2", "pillow": "pil", "pyyaml": "yaml",
             "python-ldap": "ldap", "pycrypto": "crypto", "pycryptodome": "crypto"}


def _circular(failures: list[dict], started: bool = True) -> tuple[list[dict], list[str]]:
    """Package modules that failed only by importing in a circle, imported first and on their own, at a step where the
    app starts: (the other failures, a line for each of those). veryacademy/django-ecommerce-project imports
    debug_toolbar's urls; on Django 3.1, debug_toolbar.views imported first on its own fails ("partially initialized
    module ... most likely due to a circular import"), and check said "your current stack already fails". The app's own
    start is the check of the order it imports them in. Where the app didn't start here (milesmcc/shynet's stack as it
    is: psycopg2 couldn't be built), such a module isn't checked, never a failure ("your current stack already fails"
    over debug_toolbar.views again)."""
    keep, moved = [], []
    for f in failures:
        if "most likely due to a circular import" in (f.get("error") or ""):
            moved.append(f"{f.get('imported') or f['package']} ({f['module']}): imports in a circle when imported on its "
                          + ("own, and your app starts with this step, so it is checked with your app, not on its own"
                             if started else "own, which only your app's start checks, and your app didn't start here: "
                                             "not checked"))
        else:
            keep.append(f)
    return keep, moved


def _older_setuptools(err: str, tried: str | None) -> str | None:
    """The older setuptools to build with, as a build constraint, when an old sdist's setup.py uses what today's
    removed (pip fails on it too, so check says so): django-allauth 0.4x's convert_path, setuptools<60; feedparser
    5.2.1's use_2to3, which setuptools 58 removed, not the step's Python (djangopackages read "gone in this Python"),
    setuptools<58. None: not that, or already tried."""
    if "use_2to3 is invalid" in err:
        return NO_2TO3 if tried != NO_2TO3 else None
    if not tried and re.search(r"from 'setuptools'|No module named 'pkg_resources'|setuptools\.\w+' has no attribute", err):
        return OLD_SETUPTOOLS
    return None


def _cap_ladder(prov: str, version: str, breaks: list[str] | None = None) -> list[str]:
    """The caps to try, in turn, on a dependency that moved on under the stack as it is: one minor line down at a time,
    then below this major, then below each one before (Werkzeug 3.1.9 under Flask 1.1: <3.1, <3.0, <2.0; under
    alectrocute/flaskSaaS's Flask 0.10.1, which needs <1.0, the ladder stopped at <2.0). `breaks`: the graph's breaking
    releases of it (data/curated/breaking.yml), each a rung too, so a cap stops below one as the plan's pins do
    (searx/searx: MarkupSafe 3.0.4, then <3.0, <2.1, not <3.0 and <2.0 while the plan pins 2.0.1)."""
    parts = version.split(".")
    if not (parts[0].isdigit() and len(parts) > 1 and parts[1].isdigit()):
        return []
    major, minor = int(parts[0]), int(parts[1])
    ladder = ([f"{prov}<{major}.{m}" for m in range(minor, 0, -1)][:3] + [f"{prov}<{major}.0"]
              + [f"{prov}<{k}.0" for k in range(major - 1, 0, -1)][:3])
    num = lambda v: tuple(int(x) for x in re.findall(r"\d+", v))
    more = [f"{prov}<{c}" for c in breaks or [] if num(c) <= num(version) and f"{prov}<{c}" not in ladder]
    return sorted(ladder + more, key=lambda cap: num(cap.split("<", 1)[1]), reverse=True) if more else ladder


def _floating_deps(failures: list[dict], pinned: set[str], via: dict[str, list[str]], vers: dict[str, str],
                   have: set[str]) -> dict[str, str]:
    """Caps to try when the stack as it is fails in a pinned package's own code and no import names what changed
    (jamescurtin/demo-cookiecutter-flask: environs 9.3.0 passes missing= to marshmallow's fields, which marshmallow 4.0
    removed: a TypeError in environs' call). Each dependency of that package the project doesn't pin (uv's "via"),
    capped below the major uv picked: {dependency: cap}. verify keeps only the caps that clear the failure."""
    out = {}
    for f in failures:
        who = _norm(f.get("package") or "")
        if f.get("provider") or who not in pinned:
            continue
        for d, users in via.items():
            major = vers.get(d, "").split(".")[0]
            if who in users and d not in pinned and d not in have and major.isdigit() and int(major) > 0:
                out[d] = f"{d}<{major}.0"
    return out


def _app_module(f: dict, root: Path | None) -> str | None:
    """The project's own module a failed import of its own code (a package installed from a folder of it, -e ./plugin)
    found missing: a package or module at the project's top level, which installing that folder doesn't install."""
    m = re.search(r"No module named '([\w.]+)'", f.get("error") or "") if f.get("kind") == "ModuleNotFoundError" else None
    if not m or root is None:
        return None
    top = m.group(1).split(".")[0]
    return top if (root / top / "__init__.py").is_file() or (root / f"{top}.py").is_file() else None


def _not_here(f: dict, owner: dict, skipped: list[str], optional: bool = True) -> str | None:
    """A failure that says nothing about the step: a module of a package this machine couldn't build (left out of the
    install), or an optional part of a package that needs what the package doesn't require (TabbycatDebate/tabbycat:
    django-extensions' mongodb app imports mongoengine). None: a real failure. A missing module that the step's own
    Python removed, or that a package's top-level import needs, stays one (six, pkg_resources, distutils)."""
    m = re.search(r"No module named '([\w.]+)'", f.get("error") or "")
    if not m:
        return None
    top = m.group(1).split(".")[0]
    if top in owner or top in REMOVED_STDLIB or top in ("pkg_resources", "six"):
        return None
    gone = {_norm(x.split(" ")[0]) for x in skipped}
    if top.lower() in {MODULE_OF.get(g, g.replace("-", "_")) for g in gone}:
        return f"needs {top}, which this machine couldn't build (left out above), not checked"
    if f.get("package") == "your app" or not optional:
        return None
    if "." in f.get("module", ""):
        return (f"an optional part: it needs {top}, which {f.get('imported') or f['package']} doesn't install, not "
                "checked")
    return None


def _with_stand_in(f: dict, stand_in: dict, data: dict) -> str | None:
    """A failure in, or through, a package that runs with a stand-in: a pin this machine couldn't build (left out
    above) that uv installed at another version as another pin's dependency. None: a real failure, or no stand-in."""
    if not stand_in:
        return None
    owner, requires = data.get("owner") or {}, data.get("requires") or {}
    who = {_norm(x) for x in (f.get("package"), f.get("imported"), f.get("provider")) if x and x != "your app"}
    tops = {top for top, dist in owner.items() if _norm(dist) in stand_in}
    frames = set(re.findall(r'site-packages/([\w]+)', f.get("traceback") or ""))
    hit = next((n for n in stand_in if n in who or any(n in requires.get(w, []) for w in who)), None) or \
        next((_norm(owner[t]) for t in sorted(tops & frames)), None)
    if hit is None:
        return None
    pinned, got = stand_in[hit]
    return (f"needs {hit} {pinned}, which this machine couldn't build (left out above); uv installed {hit} {got} in "
            "its place, so not checked here")


def _django_apps(py: str, names: list[str], settings: Path, work: Path, owner: dict) -> dict | None:
    """The pinned Django apps in a minimal project: setup, then each app's models, urls and views. A setup that fails
    in an app's code drops that app (a failure of its own) and tries again."""
    drop: list[str] = []
    failures, inconclusive = [], []
    for _ in range(5):
        code, out, err = _run([py, "-c", DJANGO_SCRIPT, json.dumps(names), str(settings), json.dumps(drop)], 120,
                              cwd=str(work))
        if "@@JSON@@" not in out:
            return {"apps": [], "imported": 0, "failures": failures,
                    "inconclusive": inconclusive + [f"Django apps not checked: {(err or out).strip()[-160:]}"]}
        data = json.loads(out.split("@@JSON@@", 1)[1])
        setup = data.get("setup")
        if not setup:
            break
        # whose code failed during setup: the last site-packages frame's module, the most specific app holding it
        # (django-extensions' mongodb app, not django_extensions: tabbycat's step 0 blamed the package for the
        # optional part's mongoengine), else an app of its top-level package
        frames = [m.replace("/", ".") for m in re.findall(r"site-packages/([A-Za-z_][\w/]*)\.py", setup["traceback"])]
        app = next((a for m in reversed(frames) for a in sorted(data["apps"], key=len, reverse=True)
                    if m == a or m.startswith(a + ".")), None)
        if app is None:
            tops = [m.split(".")[0] for m in frames]
            app = next((a for t in reversed(tops) for a in data["apps"] if a == t or a.startswith(t + ".")), None)
        if app is None or app in drop:
            return {"apps": data["apps"], "imported": 0, "failures": failures,
                    "inconclusive": inconclusive + [f"Django apps not checked: setup failed outside them: {setup['error'][:160]}"]}
        dist = _norm(owner.get(app.split(".")[0], app.split(".")[0]))
        f = _unchain({"module": app, "kind": setup["kind"], "error": setup["error"], "traceback": setup["traceback"]})
        if f["kind"] in INCONCLUSIVE:
            inconclusive.append(f"{dist} ({app} in INSTALLED_APPS): {f['error'][:120]}")
        else:
            failures.append({"package": dist, "imported": dist, "version": "", **f,
                             "provider": _provider(f, owner, dist)})
        drop.append(app)
    else:
        return {"apps": [], "imported": 0, "failures": failures, "inconclusive": inconclusive}
    for f in data["failed"]:
        f = _unchain(f)
        dist = _norm(f.pop("dist"))
        if f["kind"] in INCONCLUSIVE:
            inconclusive.append(f"{dist} ({f['module']}): {f['error'][:120]}")
            continue
        importer = _importer(f, owner) or dist
        failures.append({"package": importer, "imported": dist, "version": "", **f, "provider": _provider(f, owner, importer)})
    # Django's system checks on the minimal project: None when they didn't run (an app dropped, or an error running them)
    checks = data.get("checks") if not drop and not data.get("checks_error") else None
    return {"apps": data["apps"], "imported": len(data["imported"]), "failures": failures, "inconclusive": inconclusive,
            "checks": checks, "checks_error": data.get("checks_error") or (f"apps dropped: {', '.join(drop)}" if drop else None)}


def _dist_of(top: str, dists) -> str | None:
    """The distribution among `dists` that provides module `top`, by name (import_export: django-import-export;
    psycopg2: psycopg2-binary, its prebuilt twin)."""
    return next((d for d in sorted(dists) if top and (d.replace("-", "_") == top or d.replace("-", "_").endswith("_" + top)
                                                      or d.removesuffix("-binary") == top)), None)


def _last_paren(text: str) -> str:
    """What the last parentheses at the end of text say ("psycopg2 2.8.6 (nor ...) (pg_config: ...)": "pg_config: ..."),
    or "" when it doesn't end with one."""
    depth = 0
    for i in range(len(text) - 1, -1, -1):
        if text[i] == ")":
            depth += 1
        elif text[i] == "(" and depth:
            depth -= 1
            if depth == 0:
                return text[i + 1:-1]
        elif not depth:
            return ""
    return ""


def _app_missing(r: dict, st: dict, steps: list[dict], gone: set[str]) -> None:
    """The app's start couldn't import a module this plan removed (centerofci/mathesar's steps 10-16 read `No module
    named 'clevercsv'` once step 10 replaces or removes clevercsv) or one verify left out on this machine (its steps 1-2:
    psycopg2 2.8.6, which doesn't build here): say which, not the bare error, and never as a configuration failure
    the step brought (Django wraps a missing database driver in ImproperlyConfigured)."""
    names = lambda lines: {_norm(Requirement(x).name) for x in lines}
    left = {_norm(m.group(0)): _last_paren(x) for x in r.get("skipped") or [] if (m := re.match(r"[A-Za-z0-9][\w.\-]*", x))}
    lines = r.get("inconclusive") or []
    for i, line in enumerate(lines):
        m = re.search(r"No module named '([\w.]+)'", line) if line.startswith("your app (") and "): " in line else None
        top = m.group(1).split(".")[0].lower() if m else ""
        hit, out = _dist_of(top, gone), _dist_of(top, left)
        if not (hit or out):
            continue
        head = line.split("): ", 1)[0] + ")"
        if hit:
            at = next((s["n"] for s in steps if s["n"] and hit not in names(s["lines"])), st["n"])
            lines[i] = f"{head}: imports {top}" + (f", from {hit}" if hit.replace("-", "_") != top else "") + \
                f", which step {at} replaces or removes: that code change is yours"
        else:
            lines[i] = f"{head}: needs {out}, which verify left out here" + (f" ({left[out]})" if left[out] else "") + \
                ", so not checked"
        r["app_config"] = [c for c in r.get("app_config") or [] if m.group(0) not in (c.get("error") or "")]


def _yours(r: dict, st: dict, steps: list[dict]) -> None:
    """A failure to find a module that a package this plan removed provided (babybuddy: `No module named 'import_export'`
    once a deploy replaces or removes django-import-export) is the code change that deploy asks for, which verify
    can't make: not checked, never a failure of the step."""
    names = lambda lines: {_norm(Requirement(x).name) for x in lines}
    gone = names(steps[0]["lines"]) - names(st["lines"]) if st["n"] else set()
    _app_missing(r, st, steps, gone)
    if r.get("status") != "fails" or not gone:
        return
    keep = []
    for f in r.get("failures") or []:
        m = re.search(r"No module named '([\w.]+)'", f.get("error") or "")
        top = m.group(1).split(".")[0].lower() if m else ""
        hit = _dist_of(top, gone)
        if hit and not f.get("preexisting"):
            r.setdefault("inconclusive", []).append(
                f"{f['module']}: imports {top}, from {hit}, which an earlier deploy replaces or removes: that code "
                "change is yours")
        else:
            keep.append(f)
    if len(keep) < len(r.get("failures") or []):
        r["failures"] = keep
        if not keep:
            r["status"] = "ok"


def _config_brought(r: dict, before: dict | None) -> None:
    """The app's start raised a configuration error (ImproperlyConfigured, RuntimeError) where the step before started
    it with the same settings, environment and code: only packages changed, so the step brought it (feldroy/everycheese:
    django-allauth 0.55 -> 65 needs its AccountMiddleware in settings.MIDDLEWARE). A failure of the step, not "not
    checked"."""
    config = r.pop("app_config", None) or []
    if not config or r.get("app_started") or r.get("status") not in ("ok", "fails") or not (before or {}).get("app_started"):
        return
    for c in config:
        c["hint"] = ("the step before started your app with the same settings and environment: this step's packages "
                     "need a change to them (their release notes say which)")
        r["inconclusive"] = [x for x in r.get("inconclusive") or [] if not x.startswith(c["module"])]
    r["failures"] = (r.get("failures") or []) + config
    r["status"] = "fails"


def _floor_text(f: dict) -> str:
    """One fix verify hands the next round: a raise (stripe==17.1.0), a drop (pathtools: version None), a cap on a
    floating dependency (jinja2<3.1), or a removal with no version at all (django-rest-auth). DjangoGirls@22f1d8093f
    crashed here on a removal."""
    if f.get("cap"):
        return f"cap {f['cap']}"
    if f.get("remove"):
        return f"replace or remove {f.get('pin') or f['package']}" + (f" with {f['successor']}" if f.get("successor") else "")
    if f.get("version") is None:
        return f"drop {f['package']}"
    return f"{f['package']}=={f['version']}"


def _key(f: dict) -> tuple:
    return (f.get("imported") or f.get("package"), f.get("module"), (f.get("error") or "").split(" (/")[0])


def _mark_preexisting(rows: list[dict]) -> list[str]:
    """The stack as it is (step 0) is checked first. A later step's failure that step 0 already has is marked
    preexisting, and a step with no other failure is flagged preexisting_only: it fails the way the current stack
    already does, not because of the plan. Returns what the current stack already fails on, one line per cause."""
    base = next((r for r in rows if r["n"] == 0), None)
    if not base or base["status"] not in ("fails", "install-failed"):
        return []
    keys = {_key(f) for f in base.get("failures") or []}
    inst = (base.get("package"), base.get("version")) if base["status"] == "install-failed" else None
    for r in rows:
        if r["n"] == 0:
            continue
        fs = r.get("failures") or []
        for f in fs:
            f["preexisting"] = _key(f) in keys
        if r["status"] == "fails" and fs and all(f["preexisting"] for f in fs):
            r["preexisting_only"] = True
        if r["status"] == "install-failed" and inst and (r.get("package"), r.get("version")) == inst:
            r["preexisting_only"] = True
    if inst:
        return []  # the stack as it is didn't install on this machine: verify couldn't run it here (_could_not_run)
    from .cli import _clip
    vers = base.get("versions") or {}
    causes = {}
    for f in base.get("failures") or []:
        prov = f.get("provider")
        who = f"{f['package']} {vers.get(f['package'], '')}".strip()
        cause = (f"{who} with {prov} {vers.get(prov, '')}".strip() if prov and prov not in ("python", f["package"])
                 else who) + f" ({_clip((f.get('error') or '').split(' (/')[0], 90)})"
        host = _host_cause(f.get("error") or "")
        causes.setdefault((f["package"], prov), cause + (f": {f['unplannable']}" if f.get("unplannable") else "")
                          + (f": likely this machine, not your stack: {host}" if host else ""))
    return list(causes.values())


def _host_cause(err: str) -> str | None:
    """What on this machine, not in the stack, an error points at. 18F/tock's settings name US/Eastern, and Django
    checks the zone against the machine's own /usr/share/zoneinfo: Ubuntu 24.04 moved such old names to tzdata-legacy,
    so the stack as it is failed here, and check said "your current stack already fails"."""
    m = re.search(r"Incorrect timezone setting: ([\w/+-]+)|No time zone found with key ([\w/+-]+)", err)
    if m:
        return (f"its time-zone database has no {m.group(1) or m.group(2)} (on Ubuntu 24.04, old names like it are in "
                "the tzdata-legacy package)")
    m = re.search(r"(lib[\w+.-]*\.so[\d.]*): cannot open shared object file", err)
    if m:
        return f"it lacks the C library {m.group(1)}"
    return None


def _could_not_run(rows: list[dict]) -> str | None:
    """Why verify couldn't run the stack as it is on this machine, if it couldn't: never the stack's failure (a deploy
    may have what this machine lacks: a C library to build with, a package index, an x86 wheel). TabbycatDebate/tabbycat
    and flaskbb/flaskbb read "your current stack already fails" over what was this machine's, or verify's own, limit."""
    base = next((r for r in rows if r["n"] == 0), None)
    if base is None:
        return None
    if base["status"] == "install-failed":
        return f"the stack as it is doesn't install on this machine ({(base.get('detail') or '')[:220]})"
    if base["status"] == "unchecked" and "can't provide Python" not in (base.get("detail") or ""):
        return base.get("detail") or "the stack as it is wasn't checked"
    return None


CHAINED = "During handling of the above exception, another exception occurred"


def _unchain(f: dict) -> dict:
    """A fallback import that failed after the first one did, as the first failure. Flask 0.10.1's helpers try `from
    werkzeug.urls import url_quote` and, on ImportError, Python 2's `from urlparse import quote`: with Werkzeug 3 the
    last error is "No module named 'urlparse'", which named no package, so alectrocute/flaskSaaS read "your app imports
    urlparse" and verify never capped Werkzeug. The first error, Werkzeug's, is the cause."""
    err, tb = f.get("error") or "", f.get("traceback") or ""
    if CHAINED not in tb or not err.startswith("ModuleNotFoundError: No module named '"):
        return f
    first = re.findall(r"^((?:ImportError|ModuleNotFoundError): [^\n]+)", tb.split(CHAINED)[-2], re.M)
    if not first:
        return f
    cause = re.sub(r" \(/[^)]*\)$", "", first[-1])  # the module's path, as Python prints it
    if cause == err:
        return f
    return {**f, "kind": cause.split(":")[0], "absent": None,
            "error": f"{cause} (the fallback import then: {err.split(': ', 1)[1]})"}


def _provider(f: dict, owner: dict, importer: str) -> str | None:
    """Which distribution (or "python") the failing import reached for: the module named in the error."""
    err = f["error"]
    m = re.search(r"cannot import name '[^']+' from '([\w.]+)'", err) or re.search(r"No module named '([\w.]+)'", err) \
        or re.search(r"module '([\w.]+)' has no attribute", err)
    if not m:
        return None
    top = m.group(1).split(".")[0]
    dist = owner.get(top)
    if dist:
        return None if _norm(dist) == _norm(importer) else _norm(dist)
    return "python"  # the standard library: collections.Mapping, distutils, imp


CAUSED = "The above exception was the direct cause of the following exception"


def _importer(f: dict, owner: dict) -> str | None:
    """The distribution whose code made the failing import: the last site-packages frame of the traceback. A failure
    another package wraps and raises again (Django's InvalidTemplateLibrary: "ImportError raised when trying to load
    'compressor.templatetags.compress'") is the wrapped module's: vitorfs/parsifal's django-compressor 2.4.1 imports
    force_text, gone in Django 4.0, and verify blamed Django, so the failure was never recorded against compressor."""
    m = re.search(r"trying to load '([\w.]+)'", f.get("error") or "")
    if m and m.group(1).split(".")[0] in owner:
        return _norm(owner[m.group(1).split(".")[0]])
    tb = f["traceback"]
    for part in ([tb.split(CAUSED)[0]] if CAUSED in tb else []) + [tb]:
        frames = re.findall(r'File "[^"]*site-packages/([\w.]+)[/"]', part)
        for top in reversed(frames):
            top = top.removesuffix(".py")
            if top in owner:
                return _norm(owner[top])
    return None


FAILS_WITH = """
MATCH (a:Release {name: $a}), (b:Release {name: $b})
OPTIONAL MATCH (a)-[c:COMPATIBLE_WITH]->(b)
DELETE c
WITH a, b
OPTIONAL MATCH (a)-[u:UNDECLARED]->(b)
DELETE u
WITH DISTINCT a, b
MERGE (a)-[f:FAILS_WITH]->(b)
SET f.evidence = $evidence, f.error = $error, f.traceback = $traceback, f.checked = $checked,
    f.python = $python, f.platform = $platform
"""


OBSERVED_REQUIRES = """
MATCH (a:Release {name: $a}), (b:Release {name: $b})-[:RELEASE_OF]->(p:Product)
MERGE (a)-[r:REQUIRES]->(p)
SET r.spec = $spec, r.evidence = 'import check', r.source = 'lockstep verify'
"""


def record_unlinked(conn, a: str, b: str, failure: dict, python: str) -> bool:
    """A release that fails with another though its metadata names nothing of it (vitorfs/parsifal: django-compressor
    2.4.1's template tags import force_text, gone in Django 4.0; compressor 2.4 declares no Django at all). With no
    REQUIRES edge, a FAILS_WITH fact changed nothing, and the next round left the step as it was, "Fix: step 3". When
    another release of the package declares the one it failed with (compressor 4.0 declares Django 4.0), the observed
    requirement is recorded with the failure, so the next round moves the package first; it then runs only with the
    releases it was seen with until it moves. False (nothing recorded) when no release of it declares that one."""
    fixed = G.rows(conn, """MATCH (x:Release {name: $a}), (n:Release)-[:COMPATIBLE_WITH]->(:Release {name: $b})
                            WHERE n.product = x.product AND n.name <> $a RETURN n.name AS n LIMIT 1""", {"a": a, "b": b})
    if not fixed:
        return False
    title = G.rows(conn, "MATCH (b:Release {name: $b})-[:RELEASE_OF]->(p:Product) RETURN p.title AS t, b.cycle AS c",
                   {"b": b})[0]
    conn.execute(OBSERVED_REQUIRES, {"a": a, "b": b, "spec": f"nothing about {title['t']} in its metadata, but fails "
                                                         f"with {title['t']} {title['c']} when installed"})
    record(conn, a, b, failure, python)
    return True


def record(conn, a: str, b: str, failure: dict, python: str) -> None:
    conn.execute(FAILS_WITH, {"a": a, "b": b, "error": failure["error"], "traceback": failure["traceback"][-1500:],
                              "evidence": failure.get("evidence") or "import check",
                              "checked": dt.date.today().isoformat(), "python": python,
                              "platform": f"{platform.system()} {platform.machine()}"})


def _brought_by(f: dict, state: dict, pinned: set) -> bool:
    """A failure in a package outside the graph that the project doesn't pin, raised while importing a release the plan
    has (bookwyrm-social/bookwyrm: vine 1.3, which Celery 4.4 requires, imports inspect.formatargspec, gone in Python
    3.11): nothing was recorded, so three rounds kept the step. It is recorded on the release that brings it in (Celery
    4.4), so the next plan moves that one."""
    return f.get("imported") in state and f.get("package") not in state and f.get("package") not in pinned \
        and f.get("package") != f.get("imported")


def _stdlib_removal(f: dict) -> bool:
    """A failure on a name the standard library dropped (`cannot import name 'formatargspec' from 'inspect'` on Python
    3.11 and later; `No module named 'imp'`): it stays gone in every later Python, so a release failing with one fails
    with the next ones too."""
    m = re.search(r"cannot import name '\w+' from '[\w.]+' \(([^)]*)\)", f.get("error") or "")
    if m:
        return "/lib/python3" in m.group(1) and "site-packages" not in m.group(1)
    m = re.search(r"No module named '([\w.]+)'", f.get("error") or "")
    return bool(m) and m.group(1).split(".")[0] in REMOVED_STDLIB


def _later_pythons(conn, b: str) -> list[str]:
    """The graph's Python releases after b (python-3.12 -> python-3.13, ...)."""
    rows = G.rows(conn, "MATCH (r:Release {product: 'python'}) RETURN r.name AS name, r.cycle AS cycle")
    cyc = {r["name"]: r["cycle"] for r in rows}
    return sorted((n for n, c in cyc.items() if b in cyc and _cycle_key(c) > _cycle_key(cyc[b])),
                  key=lambda n: _cycle_key(cyc[n]))


def _route_hint(conn, a: str, b: str) -> str | None:
    """What would route around a recorded failure: the oldest release of a's product that declares b (bookwyrm: Celery
    4.4 fails with Python 3.12, and Celery 5.3 declares it), moved in before the step that brings b."""
    rows = G.rows(conn, """MATCH (x:Release {name: $a}), (n:Release)-[:COMPATIBLE_WITH]->(:Release {name: $b})
                           WHERE n.product = x.product RETURN n.cycle AS c""", {"a": a, "b": b})
    if not rows:
        return None
    first = min((r["c"] for r in rows), key=_cycle_key)
    title = lambda r: (G.rows(conn, "MATCH (:Release {name: $r})-[:RELEASE_OF]->(p:Product) RETURN p.title AS t",
                              {"r": r}) or [{"t": r.rsplit("-", 1)[0]}])[0]["t"]
    return f"move {title(a)} to {first} or later before this step: {title(a)} {first} declares {title(b)} {b.rsplit('-', 1)[1]}"


def _cycle_key(v: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", v)[:2])


def python_floors(res: dict, checks: dict, store) -> list[str]:
    """Steps uv can't resolve because what they move needs a newer Python than the step runs (inventree/InvenTree
    0.2.0: django-mptt 0.22 needs django-js-asset 4, which needs Python >=3.10, at a Python 3.9 step, planned before
    the Python step). The graph has django-mptt's own floor (3.9), not its dependency's. That release, and each other
    release line of the package past the step before's that uv also can't resolve on the step's Python (0.21 needs
    django-js-asset 4 too; asked of uv, one cached resolve each, not assumed), gets FAILS_WITH to every Python below
    the floor uv names, so the next plan moves Python first. Returns what was recorded."""
    from .pins import find_uv, resolve
    states, found = checks.get("states") or [], []
    for i, s in enumerate(res["steps"], 1):
        c = checks["steps"].get(s["n"]) or {}
        r, py = c.get("resolver") or {}, c.get("python")
        floor = r.get("python_floor")
        if not floor or not py or _cycle_key(py) >= _cycle_key(floor):
            continue
        st, before = states[i] if i < len(states) else {}, states[i - 1] if i - 1 < len(states) else {}
        names = {_norm(Requirement(x).name): Requirement(x).name for x in c.get("lines") or []}
        found += [(p, st[p], before.get(p), names.get(p, p), floor, py, r.get("detail") or "")
                  for p in r.get("moved_named") or [] if st.get(p)]
    if not found:
        return []
    uv, facts = find_uv(), []
    with G.open_store(store) as conn:
        pythons = G.rows(conn, "MATCH (r:Release {product: 'python'}) RETURN r.name AS name, r.cycle AS cycle")
        for product, a, was, dist, floor, py, detail in found:
            rels = G.rows(conn, "MATCH (r:Release {product: $p}) RETURN r.name AS name, r.cycle AS cycle, "
                                "r.latest AS latest", {"p": product})
            cycle = {x["name"]: x["cycle"] for x in rels}
            low = _cycle_key(cycle.get(was, "0")) if was else (0,)
            hits = {a: floor}
            for x in rels:  # the package's other lines the plan could pick instead: what does uv say of each?
                if x["name"] == a or not x["latest"] or _cycle_key(x["cycle"]) <= low or not uv:
                    continue
                other = resolve(uv, [f"{dist}=={x['latest']}"], py, set())
                if other.get("status") == "blocked" and other.get("python_floor") \
                        and _cycle_key(other["python_floor"]) > _cycle_key(py):
                    hits[x["name"]] = other["python_floor"]
            for rel, need in hits.items():
                for b in [x["name"] for x in pythons if _cycle_key(x["cycle"]) < _cycle_key(need)]:
                    record(conn, rel, b, {"error": f"{product} {cycle.get(rel, rel)} needs Python {need} or newer "
                                                   f"through a dependency, so uv can't install it on Python {py}: "
                                                   f"{detail[:240]}", "traceback": "", "evidence": "resolver"}, py)
            lines = sorted(cycle.get(rel, rel) for rel in hits)
            facts.append(f"{product} {', '.join(lines)} need{'s' if len(lines) == 1 else ''} Python {floor}+ "
                         f"(uv: {detail[:160]})")
    return facts


DEPENDS = re.compile(r"([A-Za-z0-9][\w.\-]*)==([\w.+\-]+) depends on ([A-Za-z0-9][\w.\-]*)(\{[^}]*\})?([<>=!~][^\s]*)")


def pair_conflicts(res: dict, checks: dict, store) -> list[str]:
    """Steps uv can't resolve because one release the plan has there requires another below the release the plan moved
    it to (hjlarry/flask-shop: elasticsearch 7.17.13 requires urllib3<2 on Python below 3.10, and step 7 moved urllib3
    to 2.2 at Python 3.8; 7 deploys BLOCKED). The graph keeps one edge per pair, for every Python, so it had them
    compatible. Each release of the other package that the requirement excludes gets FAILS_WITH from the first, so the
    next plan keeps them apart (whatever the Python: on 3.10 and later the pair would install). Returns what was
    recorded."""
    from packaging.specifiers import InvalidSpecifier, SpecifierSet
    states, found = checks.get("states") or [], {}
    for i, s in enumerate(res["steps"], 1):
        r = (checks["steps"].get(s["n"]) or {}).get("resolver") or {}
        st = states[i] if i < len(states) else {}
        if r.get("status") != "blocked" or not st:
            continue
        for m in DEPENDS.finditer(r.get("detail") or ""):
            a, b = _norm(m.group(1)), _norm(m.group(3))
            if a in st and b in st and a != b and (st[a], b) not in found:
                try:
                    found[(st[a], b)] = (SpecifierSet(m.group(5).rstrip(",.")), m.group(4) or "", m.group(1), m.group(3),
                                         st[b], (checks["steps"].get(s["n"]) or {}).get("python") or "")
                except InvalidSpecifier:
                    continue
    if not found:
        return []
    facts = []
    with G.open_store(store) as conn:
        for (a, b), (spec, marker, a_name, b_name, moved, py) in found.items():
            rels = G.rows(conn, "MATCH (r:Release {product: $p}) RETURN r.name AS name, r.cycle AS cycle, "
                                "r.latest AS latest", {"p": b})
            out = [x for x in rels if not spec.contains(x["latest"] or x["cycle"], prereleases=True)]
            if not any(x["name"] == moved for x in out):
                continue  # the requirement allows the release the plan has: the conflict is elsewhere
            a_ver = a.rsplit("-", 1)[1]
            when = f" ({marker.strip('{}')}; the step runs Python {py})" if marker else ""
            for x in out:
                record(conn, a, x["name"], {"error": f"{a_name} {a_ver} requires {b_name}{spec}{when}, so uv can't install "
                                                     f"it with {b_name} {x['latest'] or x['cycle']}", "traceback": "",
                                                     "evidence": "resolver"}, py)
            facts.append(f"{a_name} {a_ver} requires {b_name}{spec}{when}")
    return facts


def verify(stack: str, until: dt.date | None = None, store=G.STORE_DIR, rounds: int = 3, budget: float = 900,
           progress=None, budget_plan: float | None = None, on_plan=None, retry_plan: float | None = None,
           settings: str | None = None, env: dict | None = None, flask_app: str | None = None) -> dict:
    """Plan, install and import each step; record failures between releases in the graph and plan again. settings:
    the Django settings module to start the app with, when the project names none verify finds (--settings).
    flask_app: the Flask app to start, module:object (--app). env:
    environment variables for the app's start only (--env), never written to the results (their names are)."""
    from . import api
    uv = find_uv()
    if not uv:
        return {"stack": stack, "error": "uv not found (pip install uv)"}
    t0 = time.monotonic()
    history = []
    floors: list[dict] = []  # tested raises of packages outside the graph, applied by the next round's plan
    work = Path(tempfile.mkdtemp(prefix="lockstep-verify-"))
    try:
        with G.open_store(store, read_only=True) as conn:
            st0 = api.load_stack(conn, stack)
        from .project import use
        use(st0.source)  # the project's own code, for a requirement on it (-e .)
        app = (django_project(st0.source, work, settings) if "django" in st0.components else
               flask_project(st0.source, work, flask_app) if "flask" in st0.components or "flask" in st0.pins else None)
        if app is not None and env:
            app["env"] = dict(env)
        last_round = 0.0
        prev = None  # the last complete round: (history entry, plan, checks)
        replanned: list[str] = []  # Python floors found by the resolver and planned around (python_floors)
        for rnd in range(1, rounds + 1):
            round_start = time.monotonic()
            if rnd > 1 and round_start - t0 + last_round > budget:
                break  # another round wouldn't finish in time: report the last complete one
            if progress:
                progress(f"round {rnd}: planning")
            res = api.plan(stack, until, store=store, check=None, checks_out=True, budget=budget_plan, floors=floors,
                           retry=retry_plan if rnd == 1 else None)
            if rnd == 1 and (res.get("budget_used") or 0) > (budget_plan or 0):
                budget_plan = res["budget_used"]  # the first round's plan needed the longer search: so do the next
            checks = res.pop("_checks")
            # a step uv blocks because what it moves needs a newer Python (InvenTree's django-mptt 0.22): record it
            # and plan again before installing anything; not counted as a round, at most twice, when there is time
            for _ in range(2):
                if budget - (time.monotonic() - t0) < 2 * (res.get("budget_used") or budget_plan or 30) + 120:
                    break
                facts = python_floors(res, checks, store) or pair_conflicts(res, checks, store)
                if not facts:
                    break
                replanned += facts
                if progress:
                    progress(f"round {rnd}: planning again (uv can't install a step)")
                res = api.plan(stack, until, store=store, check=None, checks_out=True, budget=budget_plan, floors=floors)
                checks = res.pop("_checks")
            if replanned:
                res["notes"].insert(0, "Planned again before installing: uv couldn't install a step of the first plan "
                                       "because " + "; ".join(replanned) + ". That is now in the graph (FAILS_WITH), "
                                       "and this plan is made with it.")
            if app and not app.get("skip"):  # the pins the plan set aside as development-only, for the app's start
                app["dev_pins"] = {n: st0.pins[n] for n in res.get("dev") or [] if n in st0.pins}
            if on_plan and rnd == 1:
                on_plan(res)
            if not res["steps"] and not res.get("problems"):
                # nothing to move (nickjj/docker-flask-example at HEAD, Python 3.15): nothing to install either. Its
                # reason said "the stack has no Python version", as the plan checks no pins without a step
                return {"stack": stack, "rounds": [], "seconds": time.monotonic() - t0, "plan": res, "checks": checks,
                        "caps": [], "app": _shown(app), "here": None, "not_run": "no deploys to check",
                        "platform": f"{platform.system()} {platform.machine()}"}
            states = checks.get("states") or [{}]
            steps = [{"n": 0, "summary": "the stack as it is", "lines": checks.get("start_lines") or [],
                      "python": checks.get("start_python"), "python_outside": checks.get("start_python_outside"),
                      "state": states[0]}]
            for i, s in enumerate(res["steps"], 1):
                c = checks["steps"].get(s["n"], {})
                steps.append({"n": s["n"], "summary": s["summary"], "lines": c.get("lines") or [],
                              "python": c.get("python"), "python_outside": c.get("python_outside"),
                              "state": states[i] if i < len(states) else {},
                              "at": sorted(m["to"] for m in s.get("moves") or [])})
            new_floors = []
            recorded, rows = [], []
            last_key, last_row = None, None
            fixed: dict = {}
            start_lines = set(checks.get("start_lines") or [])

            def as_locked(st: dict) -> set[str]:
                """Pins found only in a lock file, where the step still has the lock file's own line (not one the plan
                moved): those may be left out when they alone conflict."""
                return {_norm(Requirement(x).name) for x in st["lines"] if x in start_lines
                        and _norm(Requirement(x).name) in {_norm(n) for n in res.get("lock_only") or []}}

            def room(need: float = 60) -> bool:
                """Time left for another install: a fix attempt is one too (babybuddy's fixes ran check 5 min past its
                limit), so none starts within a minute of the budget."""
                return budget - (time.monotonic() - t0) > need

            def floating_caps(st: dict, r: dict) -> list[str]:
                """The current stack fails because a dependency it doesn't pin moved on (nickjj/build-a-saas-app-with-flask:
                Jinja2 3.1 and WTForms 3 break it today). Cap each such dependency below the release uv picked (jinja2<3.1,
                wtforms<3.0) and install step 0 again: the caps that make it import go into every step's pins."""
                pinned = {_norm(Requirement(x).name) for x in st["lines"]}
                vers = r.get("versions") or {}
                steps_down: dict[str, list[str]] = {}  # each provider's caps to try: one minor line down, then below the major
                provs = sorted({f.get("provider") for f in r.get("failures") or []} - {None, "python"})
                breaks: dict[str, list[str]] = {}  # the graph's breaking releases of each: rungs of its ladder
                if provs:
                    with G.open_store(store, read_only=True) as conn:
                        for x in G.rows(conn, "MATCH (b:Release) WHERE b.product IN $q AND b.breaking IS NOT NULL "
                                              "RETURN b.product AS p, b.cycle AS c", {"q": provs}):
                            breaks.setdefault(x["p"], []).append(x["c"])
                for f in r.get("failures") or []:
                    prov = f.get("provider")
                    if not prov or prov == "python" or prov in pinned or prov not in vers or prov in steps_down:
                        continue
                    ladder = _cap_ladder(prov, vers[prov], breaks.get(prov))
                    if ladder:
                        steps_down[prov] = ladder
                # no import names one: the dependencies the failing package's pin leaves floating (_floating_deps)
                guessed = _floating_deps(r.get("failures") or [], pinned, (checks.get("start") or {}).get("via") or {},
                                         vers, set(steps_down))
                steps_down.update({d: [c] for d, c in guessed.items()})
                if not steps_down:
                    return []
                at = {p: 0 for p in steps_down}
                first = {_key(f) for f in r.get("failures") or []}
                r2 = None
                for k in range(6):
                    if not room():
                        break
                    caps = {p: steps_down[p][at[p]] for p in steps_down}
                    r2 = check_step(uv, st["lines"] + sorted(caps.values()), st["python"], work, f"{rnd}-0-caps{k}",
                                    lock_only=as_locked(st))
                    if r2["status"] not in ("ok", "fails"):
                        return []
                    still = {f.get("provider") for f in r2.get("failures") or []}
                    moved = False
                    for p in steps_down:
                        if p in still and at[p] + 1 < len(steps_down[p]):
                            at[p] += 1
                            moved = True
                    if not moved:
                        break
                if r2 is None:
                    return []
                gone = first - {_key(f) for f in r2.get("failures") or []}
                if not gone:
                    return []
                keep = {p: c for p, c in caps.items() if p not in still}
                for p in sorted(set(guessed) & set(keep)) if len(keep) > 1 else []:
                    # a guessed cap the failure doesn't need (python-dotenv<1.0 beside marshmallow<4.0): left out
                    if not room():
                        break
                    rest = {q: c for q, c in keep.items() if q != p}
                    r3 = check_step(uv, st["lines"] + sorted(rest.values()), st["python"], work,
                                    f"{rnd}-0-caps-{p}", lock_only=as_locked(st))
                    if r3["status"] in ("ok", "fails") and not gone & {_key(f) for f in r3.get("failures") or []}:
                        keep = rest
                return sorted(keep.values())

            def successor(pkg: str) -> str | None:
                """The package the graph says replaces this one (django-rest-auth: dj-rest-auth), if any."""
                with G.open_store(store, read_only=True) as conn:
                    rows = G.rows(conn, "MATCH (:Product {name: $p})-[:REPLACED_BY]->(q:Product) RETURN q.name AS q", {"p": pkg})
                return rows[0]["q"] if rows else None

            def drop_fix(pkg: str, ver: str, cause: str, st: dict, rnd: int) -> str:
                """A package outside the graph doesn't build on this step's Python (pathtools 0.1.2: imp). Which pins
                need it (uv's resolution of the start says: watchdog)? Unpin those, drop it, install and import again."""
                via = (checks.get("start") or {}).get("via") or {}
                pinned_names = {_norm(Requirement(x).name) for x in st["lines"]}
                needs = [d for d in via.get(pkg) or [] if d in pinned_names and d not in st["state"]]
                what = f"{pkg} {ver} doesn't build on Python {st['python']} ({_cause_said(cause, gone=True)})"
                if pkg in pinned_names and not needs:
                    return what + f": replace or remove it first"
                lines = [x for x in st["lines"] if _norm(Requirement(x).name) not in {pkg, *needs}] + needs
                if not room():
                    return what + ": replace or remove it first (dropping it wasn't tried: the time limit ran out)"
                r2 = check_step(uv, lines, st["python"], work, f"{rnd}-{st['n']}-drop-{pkg}", lock_only=as_locked(st))
                got = r2.get("versions", {})
                olds = {_norm(Requirement(x).name): (x.split("==")[1] if "==" in x else None) for x in st["lines"]}
                if r2["status"] in ("ok", "fails") and pkg not in got and all(_higher(got.get(d), olds.get(d)) for d in needs) and \
                        not any(x.get("package") in needs for x in r2.get("failures", [])):
                    if st.get("at"):
                        new_floors.extend([{"package": d, "version": got[d], "at": st["at"]} for d in needs]
                                          + [{"package": pkg, "version": None, "at": st["at"]}])
                    return (what + f", and only {', '.join(needs)} need{'s' if len(needs) == 1 else ''} it: raise "
                            + ", ".join(f"{d} to {got[d]}" for d in needs) + f" and drop {pkg}; installed so, the step "
                            "imports" + (" (the next round plans it in)" if st.get("at") else ""))
                return what + (f"; {', '.join(needs)} need{'s' if len(needs) == 1 else ''} it, and no newer release of "
                               "them installs without it here" if needs else "") + ": replace or remove it first"

            def where(pkg: str) -> str:
                return "set aside by the plan" if pkg in st0.components else "outside the graph"

            def held_by(pkg: str, st: dict, new: str | None, was: str | None) -> list[str]:
                """The step's pins in the graph that hold pkg where it is: uv, given pkg unpinned, picked the same release
                again, and they require it (uv's resolution of the start says so)."""
                if not new or not was or _higher(new, was):
                    return []
                via = (checks.get("start") or {}).get("via") or {}
                pinned_names = {_norm(Requirement(x).name) for x in st["lines"]}
                return [d for d in via.get(pkg) or [] if d in st["state"] and d in pinned_names]

            def parent_fix(pkg: str, was: str, st: dict, fail: dict | None) -> str:
                """milesmcc/shynet: vine 1.3.0 doesn't import on Python 3.12 (inspect.formatargspec), and celery 4.4.7
                requires exactly it, so "replace or remove vine==1.3.0 first" couldn't be done. The pin that holds it
                must move: said so, and where Python is the cause, that pin's release FAILS_WITH this Python is
                recorded, so the next round plans it forward (Celery 4.4 -> 5) before this step."""
                held = held_by(pkg, st, was, was)
                pins = {_norm(Requirement(x).name): x.split("==")[1] for x in st["lines"] if "==" in x}
                who = ", ".join(f"{d} {pins.get(d, '')}".strip() for d in held)
                said = (f"{pkg} {was} is held here by {who}, which require{'s' if len(held) == 1 else ''} it, so it can't "
                        f"move or go while {'that stays' if len(held) == 1 else 'those stay'}: "
                        f"{' or '.join(held)} must move first")
                b = st["state"].get("python")
                if not (st["n"] and b and (fail or {}).get("provider") == "python"):
                    return said + " (this plan doesn't move it)"
                facts = []
                with G.open_store(store) as conn:
                    for d in held:
                        a = st["state"][d]
                        if not G.rows(conn, "MATCH (:Release {name: $a})-[:REQUIRES]->(:Product {name: 'python'}) "
                                            "RETURN count(*) AS n", {"a": a})[0]["n"]:
                            continue
                        record(conn, a, b, {"error": f"{d} {pins.get(d, '')} requires {pkg} {was}, which doesn't import on "
                                                     f"Python {st['python']}: " + (fail or {}).get("error", "")[:200],
                                            "traceback": (fail or {}).get("traceback", "")}, st["python"])
                        recorded.append((a, b))
                        facts.append(f"{a} FAILS_WITH {b}")
                if fail is not None:
                    fail.setdefault("facts", []).extend(facts)
                return said + (f": recorded {', '.join(facts)}, so the next round moves {' and '.join(held)} before this "
                               "step" if facts else " (this plan doesn't move it)")

            def loose_fix(pkg: str, st: dict, rnd: int, fail: dict | None = None) -> str:
                """A package outside the graph fails to import: install the step again with it unpinned. Does uv's pick
                import? Then raise the pin to it; does none? Then replace or remove it first."""
                if pkg in fixed:
                    return fixed[pkg]
                old = next((x for x in st["lines"] if _norm(Requirement(x).name) == pkg), pkg)
                lines = [x for x in st["lines"] if _norm(Requirement(x).name) != pkg] + [pkg]
                if not room():
                    return f"{pkg} is {where(pkg)}: a newer release of it may import here (not tried: the time limit ran out)"
                r2 = check_step(uv, lines, st["python"], work, f"{rnd}-{st['n']}-{pkg}", lock_only=as_locked(st), app=app)
                new = r2.get("versions", {}).get(pkg)
                was = (old.split("==")[1] if "==" in old else None)
                if r2["status"] in ("ok", "fails") and _higher(new, was) and \
                        not any(x.get("package") == pkg for x in r2.get("failures", [])):
                    fixed[pkg] = (f"{pkg} is {where(pkg)}, so the plan doesn't move it. Raise {old} to {pkg}=={new} "
                                  f"in this step: installed with the step's other pins, it imports"
                                  + (" (the next round plans it in)" if st["n"] and st.get("at") else ""))
                    if st["n"] and st.get("at") and not any(f["package"] == pkg for f in floors):
                        new_floors.append({"package": pkg, "version": new, "at": st["at"]})
                elif held_by(pkg, st, new, was):
                    fixed[pkg] = parent_fix(pkg, was, st, fail)
                else:
                    succ = successor(pkg)
                    fixed[pkg] = (f"{pkg} is {where(pkg)}, so the plan doesn't move it, and no release of it imports "
                                  f"with this step{' (uv picked ' + new + ')' if new else ''}: "
                                  + (f"replace it with {succ}" if succ else f"replace or remove {old}")
                                  + " first, in its own deploy" + (" (the next round plans it in)" if st["n"] and st.get("at") else ""))
                    if st["n"] and st.get("at") and not any(f["package"] == pkg for f in floors + new_floors):
                        new_floors.append({"package": pkg, "remove": True, "at": st["at"], "pin": old, "successor": succ,
                                           "why": ((fail or {}).get("module", pkg) + ": "
                                                   + (fail or {}).get("error", "").split(" (/")[0])[:200]})
                return fixed[pkg]
            base_tops = None  # the modules the stack as it is installed (step 0), for the app check's absent modules
            for st in steps:
                try:
                    if time.monotonic() - t0 > budget:
                        rows.append({"n": st["n"], "summary": st["summary"], "status": "unchecked",
                                     "detail": f"the {budget:.0f} s budget ran out"})
                        continue
                    if progress:
                        progress(f"round {rnd}: installing and importing step {st['n']} of {len(steps) - 1}")
                    if not st["python"]:
                        rows.append({"n": st["n"], "summary": st["summary"], "status": "unchecked", "detail":
                                     f"uv can't provide Python {st['python_outside']} here (there is no uv download of "
                                     "it, and none is installed)" if st.get("python_outside")
                                     else "the stack has no Python version"})
                        continue
                    key = (tuple(st["lines"]), st["python"])
                    if key == last_key:  # an npm, database or OS-only step: the same Python install as the step before
                        rows.append({**last_row, "n": st["n"], "summary": st["summary"], "same_as": last_row["n"],
                                     "failures": [{**f, "facts": []} for f in last_row.get("failures", [])]})
                        continue
                    probe: dict = {}
                    r = check_step(uv, st["lines"], st["python"], work, f"{rnd}-{st['n']}", lock_only=as_locked(st), app=app,
                                   had=base_tops, probe=probe)
                    if st["n"] == 0:
                        base_tops = probe.get("owner")
                    _yours(r, st, steps)
                    _config_brought(r, last_row)
                    if st["n"] == 0 and r["status"] == "fails":
                        caps = floating_caps(st, r)
                        if caps:
                            r["capped"] = caps
                            new_floors.extend({"package": _norm(Requirement(c).name), "cap": c, "at": []} for c in caps
                                              if not any(f.get("cap") == c for f in floors))
                    r.update({"n": st["n"], "summary": st["summary"], "python": st["python"]})
                    rows.append(r)
                    last_key, last_row = key, r
                    if r["status"] == "install-failed" and r.get("python_cause") and st["n"] != 0 \
                            and r.get("package") and r["package"] not in st["state"]:
                        r["hint"] = drop_fix(r["package"], r.get("version") or "", r["python_cause"], st, rnd)
                    if r["status"] == "install-failed" and r.get("python_cause") and st["n"] != 0:
                        a, b = st["state"].get(r.get("package") or ""), st["state"].get("python")
                        if a and b:
                            with G.open_store(store) as conn:
                                fail = {"error": f"{r['package']} {r['version']} doesn't build on Python {st['python']}: "
                                                 f"{r['python_cause']}", "traceback": ""}
                                record(conn, a, b, fail, st["python"])
                            r["facts"] = [f"{a} FAILS_WITH {b}"]
                            recorded.append((a, b))
                    pinned = {_norm(x) for x in _names(st["lines"])}
                    for f in r.get("failures", []):
                        f["facts"] = []
                        prov = f.get("provider")
                        if prov and prov != "python" and prov not in pinned:
                            f["hint"] = (f"{prov} isn't one of your pins, so uv installed its newest "
                                         f"({r.get('versions', {}).get(prov, '?')}): pin a release that still has what "
                                         f"{f['package']} imports, or move {f['package']}")
                        elif f["package"] not in st["state"] and f["package"] in pinned and not f.get("hint"):
                            f["hint"] = loose_fix(f["package"], st, rnd, f)
                        a = st["state"].get(f["package"])
                        b = st["state"].get(f["provider"]) if f.get("provider") else None
                        if not a and _brought_by(f, st["state"], pinned):
                            a = st["state"][f["imported"]]
                            f["via"] = f["package"]
                            with G.open_store(store, read_only=st["n"] == 0) as conn:
                                linked = G.rows(conn, "MATCH (:Release {name: $a})-[:REQUIRES]->(:Product {name: $p}) "
                                                      "RETURN count(*) AS n", {"a": a, "p": f["provider"]})[0]["n"]
                                if not linked and st["n"] != 0 and record_unlinked(conn, a, b, f, st["python"]):
                                    f["facts"].append(f"{a} REQUIRES {f['provider']} (observed), {a} FAILS_WITH {b}")
                                    recorded.append((a, b))
                                elif not linked:
                                    # no edge to record the failure on, so the plan can't route around it: say why
                                    says = G.rows(conn, "MATCH (:Release {name: $a})-[:REQUIRES]->(p:Product) "
                                                        "WHERE p.name <> 'python' RETURN count(*) AS n", {"a": a})[0]["n"]
                                    f["unplannable"] = (
                                        f"{f['package']} {r.get('versions', {}).get(f['package'], '')} declares no requirements in its PyPI metadata "
                                        f"(an old sdist), so the graph has no edge between it and {f['provider']}: the "
                                        "failure can't be recorded, and the plan can't route around it"
                                        if not says else
                                        f"{f['package']} {r.get('versions', {}).get(f['package'], '')} declares nothing about {f['provider']}, so the "
                                        "graph has no edge to record the failure on, and the plan can't route around it")
                                elif st["n"] != 0:
                                    record(conn, a, b, f, st["python"])
                                    f["facts"].append(f"{a} FAILS_WITH {b}")
                                    recorded.append((a, b))
                                    if f.get("provider") == "python" and _stdlib_removal(f):
                                        for later in _later_pythons(conn, b):  # gone for good: not the next round's
                                            record(conn, a, later, f, st["python"])
                                            recorded.append((a, later))
                                if (a, b) in recorded and not f.get("hint"):
                                    f["hint"] = _route_hint(conn, a, b)
                except Exception as exc:  # one step's error is reported, and the run carries on
                    err = f"verify error at step {st['n']}: {type(exc).__name__}: {exc}"[:300]
                    if rows and rows[-1]["n"] == st["n"]:
                        rows[-1]["verify_error"] = err
                    else:
                        rows.append({"n": st["n"], "summary": st["summary"], "status": "unchecked", "detail": err,
                                     "verify_error": err})
            today = _mark_preexisting(rows)
            history.append({"round": rnd, "plan_steps": len(res["steps"]), "rows": rows, "recorded": recorded,
                            "already_fails": today, "caps_used": [f["cap"] for f in floors if f.get("cap")],
                            "raised": [_floor_text(f) for f in new_floors],
                            "notes": res["notes"], "problems": res["problems"]})
            cut = any("budget ran out" in (r.get("detail") or "") for r in rows)
            if cut and prev is not None:  # this round didn't finish in time: the previous one is the answer
                history.pop()
                _, res, checks = prev
                break
            prev = (history[-1], res, checks)
            last_round = time.monotonic() - round_start
            floors += new_floors
            if not recorded and not new_floors:
                break
            if time.monotonic() - t0 > budget:  # no time for another round: report what this one found
                break
        return {"stack": stack, "rounds": history, "seconds": time.monotonic() - t0, "plan": res, "checks": checks,
                "caps": [f["cap"] for f in floors if f.get("cap")], "app": _shown(app),
                "here": _could_not_run(history[-1]["rows"]) if history else None,
                "platform": f"{platform.system()} {platform.machine()}"}
    finally:
        shutil.rmtree(work, ignore_errors=True)
