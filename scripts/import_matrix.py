"""Install and import Flask-ecosystem releases the graph allows together, and keep what fails as facts.

  .venv/bin/python scripts/import_matrix.py [--store DIR] [--python 3.9]

Each Flask release line is installed with the newest Werkzeug the graph allows for it, and each extension's release
lines with each Flask line the graph allows for them (and the newest Werkzeug that imported with that Flask). Each set is
installed in a throwaway venv (uv) and its package imported (lockstep/verify.py).

A failure names the package whose code made the import (the importer) and the package it reached into (the provider):
"cannot import name 'safe_str_cmp' from 'werkzeug.security'". The script then reads the provider's wheels, one per
release line in the graph, and finds every line whose module no longer defines that name (Werkzeug 2.1 and later here).
Each (importer line, provider line) pair the graph allowed becomes a fact in data/curated/import-checks.yml, with the
error and the end of the traceback; the build turns each into a FAILS_WITH edge in place of the edge that allowed it.
"""
from __future__ import annotations

import argparse
import ast
import datetime as dt
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from lockstep import graph as G  # noqa: E402
from lockstep.pins import find_uv  # noqa: E402
from lockstep.stack import resolve_cycle  # noqa: E402
from lockstep.verify import check_step  # noqa: E402

EXTENSIONS = ["flask-login", "flask-wtf", "flask-babel", "flask-bcrypt", "flask-sqlalchemy", "flask-migrate",
              "flask-caching", "flask-mail", "flask-restx", "flask-restplus", "flask-script", "flask-cors",
              "flask-marshmallow", "flask-session", "flask-admin", "flask-socketio", "flask-jwt-extended",
              "flask-limiter", "flask-restful"]
OUT = ROOT / "data" / "curated" / "import-checks.yml"
WHEELS = Path(tempfile.gettempdir()) / "lockstep-import-matrix-wheels"


def lines(conn, product: str) -> list[dict]:
    return G.rows(conn, "MATCH (r:Release {product: $p}) RETURN r.name AS name, r.cycle AS cycle, r.latest AS latest "
                        "ORDER BY r.released", {"p": product})


def allowed(conn, a: str, product: str) -> list[str]:
    return [r["b"] for r in G.rows(conn, """
        MATCH (a:Release {name: $a})-[e:COMPATIBLE_WITH|UNDECLARED]->(b:Release {product: $p}) RETURN b.name AS b""",
        {"a": a, "p": product})]


def defines(product: str, version: str, module: str, name: str | None) -> bool | None:
    """Does this release's wheel have `module` (and, if given, `name` at its top level)? None: couldn't tell."""
    WHEELS.mkdir(exist_ok=True)
    pip = ROOT / ".venv" / "bin" / "pip"
    found = list(WHEELS.glob(f"{product.replace('-', '_')}-{version}-*.whl")) + \
        list(WHEELS.glob(f"{product.replace('-', '_').title()}-{version}-*.whl"))
    if not found:
        subprocess.run([str(pip), "download", "--quiet", "--no-deps", "--only-binary", ":all:", "-d", str(WHEELS),
                        f"{product}=={version}"], capture_output=True, timeout=120)
        found = [p for p in WHEELS.glob("*.whl")
                 if re.sub(r"[-_.]", "-", p.name.split("-")[0]).lower() == product and p.name.split("-")[1] == version]
    if not found:
        return None
    z = zipfile.ZipFile(found[0])
    path = module.replace(".", "/")
    src = None
    for cand in (f"{path}.py", f"{path}/__init__.py"):
        if cand in z.namelist():
            src = z.read(cand)
            break
    if src is None:
        return False  # the module itself is gone
    if name is None:
        return True
    tree = ast.parse(src)
    names: set[str] = set()

    def collect(body) -> None:  # top-level statements, and those inside `if` / `try` blocks at the top level
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(node.name)
            elif isinstance(node, ast.Assign):
                names.update(t.id for t in node.targets if isinstance(t, ast.Name))
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                names.add(node.target.id)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                names.update((a.asname or a.name).split(".")[0] for a in node.names)
            elif isinstance(node, ast.If):
                collect(node.body)
                collect(node.orelse)
            elif isinstance(node, ast.Try):
                collect(node.body)
                for h in node.handlers:
                    collect(h.body)
                collect(node.orelse)
    collect(tree.body)
    if name in names:
        return True
    return None if "__getattr__" in names else False  # a module __getattr__ may still serve it (a deprecation shim)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--store", default=str(G.STORE_DIR))
    ap.add_argument("--python", default="3.9")
    ap.add_argument("--rerun", metavar="LOG", help="install again only the sets a previous run's log says failed, and add "
                    "their facts to the existing file")
    args = ap.parse_args()
    uv = find_uv()
    work = Path(tempfile.mkdtemp(prefix="import-matrix-"))
    facts: dict[tuple[str, str], dict] = {}
    if args.rerun and OUT.exists():
        facts = {(f["from"], f["to"]): f for f in (yaml.safe_load(OUT.read_text()) or {}).get("facts") or []}
    tried = 0
    today = dt.date.today().isoformat()
    with G.open_store(args.store, read_only=True) as conn:
        products = {r["p"] for r in G.rows(conn, "MATCH (p:Product) RETURN p.name AS p")}
        latest = {r["name"]: r["latest"] for p in ["flask", "werkzeug", *EXTENSIONS] if p in products
                  for r in lines(conn, p)}
        requires = lambda a, p: bool(G.rows(conn, "MATCH (:Release {name: $a})-[:REQUIRES]->(:Product {name: $p}) "
                                                  "RETURN 1 AS x", {"a": a, "p": p}))

        def learn(res: dict, label: str) -> None:
            """Turn each failure into facts: the importer's line against every provider line whose wheel lacks the name."""
            for x in res.get("failures", []):
                imp, prov = x.get("package"), x.get("provider")
                if not imp or not prov or prov == "python" or imp not in products or prov not in products:
                    continue
                iv = res["versions"].get(imp)
                if not iv:
                    continue
                a = f"{imp}-{resolve_cycle(imp, iv)}"
                m = re.search(r"cannot import name '(\w+)' from '([\w.]+)'", x["error"])
                n = re.search(r"No module named '([\w.]+)'", x["error"])
                if not (m or n):
                    continue
                module, name = (m.group(2), m.group(1)) if m else (n.group(1), None)
                if not requires(a, prov):
                    # Flask-Login 0.5 imports Werkzeug without requiring it: no edge to correct there. But a Flask line
                    # whose oldest allowed Werkzeug already lacks the name always installs one that lacks it
                    if prov != "werkzeug" or not requires(a, "flask"):
                        continue
                    for f in allowed(conn, a, "flask"):
                        ws = G.rows(conn, "MATCH (:Release {name: $f})-[:COMPATIBLE_WITH|UNDECLARED]->(w:Release {product: 'werkzeug'}) "
                                          "RETURN w.latest AS v ORDER BY w.released LIMIT 1", {"f": f})
                        if ws and defines("werkzeug", ws[0]["v"], module, name) is False and (a, f) not in facts:
                            facts[(a, f)] = {"from": a, "to": f, "error": x["error"].split(" (/")[0],
                                             "missing": f"{module}.{name}" if name else module,
                                             "why": f"every Werkzeug {f} allows lacks it (from {ws[0]['v']} on)",
                                             "seen": label, "traceback": x["traceback"][-500:],
                                             "python": args.python, "checked": today}
                    continue
                for b in allowed(conn, a, prov):
                    ver = G.rows(conn, "MATCH (r:Release {name: $b}) RETURN r.latest AS v", {"b": b})[0]["v"]
                    if defines(prov, ver, module, name) is False and (a, b) not in facts:
                        facts[(a, b)] = {"from": a, "to": b, "error": x["error"].split(" (/")[0],
                                         "missing": f"{module}.{name}" if name else module,
                                         "seen": label, "traceback": x["traceback"][-500:],
                                         "python": args.python, "checked": today}

        def run(pins: dict[str, str], label: str) -> dict:
            nonlocal tried
            tried += 1
            res = check_step(uv, [f"{p}=={latest[r]}" for p, r in pins.items()], args.python, work, label, timeout=180)
            print(f"  {label:<46} {res['status']}" + (f": {res['failures'][0]['error'][:100]}" if res.get("failures")
                                                      else f": {res.get('detail', '')[:100]}" if res["status"] != "ok"
                                                      else ""), flush=True)
            learn(res, label)
            return res

        if args.rerun:
            for line in Path(args.rerun).read_text().splitlines():
                if " fails: " not in line:
                    continue
                label = line.split(" fails: ")[0].strip()
                parts = [p.strip() for p in label.split(" + ")]
                pins = {p.rsplit("-", 1)[0]: p for p in parts}
                if all(r in latest for r in pins.values()):
                    run(pins, label)
            parts = None
        good_w: dict[str, str] = {}  # flask line -> the newest Werkzeug line it imported with
        for f in ([] if args.rerun else lines(conn, "flask")):
            for w in reversed(allowed(conn, f["name"], "werkzeug")):
                if run({"flask": f["name"], "werkzeug": w}, f"{f['name']} + {w}")["status"] == "ok":
                    good_w[f["name"]] = w
                    break
        for ext in ([] if args.rerun else [e for e in EXTENSIONS if e in products]):
            for r in lines(conn, ext):
                for f in reversed(allowed(conn, r["name"], "flask")):
                    if f in good_w:
                        run({ext: r["name"], "flask": f, "werkzeug": good_w[f]}, f"{r['name']} + {f} + {good_w[f]}")
    OUT.write_text("# Written by scripts/import_matrix.py: pairs of release lines the graph allowed together that fail to\n"
                   "# import, each found by installing in a throwaway venv (uv) and confirmed in the provider's wheels\n"
                   "# (the name or module is gone). The build turns each into a FAILS_WITH edge.\n"
                   + yaml.safe_dump({"facts": sorted(facts.values(), key=lambda f: (f["from"], f["to"]))},
                                    sort_keys=False, allow_unicode=True, width=120))
    print(f"{len(facts)} failing pairs from {tried} installs -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
