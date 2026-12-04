"""The claim sweep: does a step the plan calls safe actually start the app?

  .venv/bin/python scripts/claim_sweep.py run proof/claim-sweep/repos.txt <raw dir>    # lockstep check, one at a time
  .venv/bin/python scripts/claim_sweep.py table <raw dir>                              # proof/claim-sweep/results.json

`run` calls `lockstep check <repo> --json` for each repo (its own 10-minute limit; the store is copied, never
changed) and keeps each raw result. `table` counts, per repo, over the plan's deploys (a "replace or remove" deploy is
a code change, counted apart):

- declared: no TEST, UNVERIFIED or BLOCKED badge (every pair a step changes is declared compatible, pins resolve);
- verified: lockstep verify installed the step and every package imported;
- claimed: declared or verified;
- app started / app fails / app not checked, from verify's start of the project's own app (Flask: its app or
  create_app(), and db.create_all() on SQLite; Django: its settings, django.setup(), its urls). A failure the stack
  as it is already has today is not the plan's. "Not checked": the step's Python has no build on this machine, the
  app needs settings or a database server it doesn't have here, or its code imports a package an earlier deploy
  replaced (the code change is the user's).
- false claim: a claimed deploy whose app fails, or whose packages fail to install or import, for a cause the plan
  brought, the first time that failure appears. A failure in the app's own code at a deploy flagged BREAKING
  (veryacademy's views import `force_text`, gone in Django 4.0) is the code change the badge warns about: counted as
  "your code" instead. The same failure at later deploys (markdown 2.6.6 still not building
  on Python 3.12 two deploys after the flagged Python 3.12 deploy) is counted once, as carried over.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def run(listing: Path, raw: Path) -> None:
    raw.mkdir(parents=True, exist_ok=True)
    for line in listing.read_text().splitlines():
        target = line.split("#")[0].strip()
        if not target:
            continue
        out = raw / (target.replace("/", "__").replace("@", "__") + ".json")
        if out.exists():
            continue
        t0 = time.monotonic()
        try:
            res = subprocess.run([str(ROOT / ".venv" / "bin" / "lockstep"), "check", target, "--json"],
                                 capture_output=True, text=True, timeout=900)
            body = json.loads(res.stdout) if res.stdout.strip().startswith("{") else {
                "crash": (res.stderr or res.stdout).strip()[-600:], "code": res.returncode}
        except subprocess.TimeoutExpired:
            body = {"crash": "no result within 15 minutes"}
        body["target"], body["seconds"] = target, round(time.monotonic() - t0)
        out.write_text(json.dumps(body))
        print(f"{target}: {body['seconds']} s" + (f"  CRASH {body['crash'][:200]}" if body.get("crash") else ""), flush=True)


def _own_code(f: dict) -> bool:
    """The failing line is the app's own (the traceback's innermost frame is outside site-packages and the stdlib)."""
    import re
    frames = re.findall(r'File "([^"]+)"', f.get("traceback") or "")
    return bool(frames) and "site-packages" not in frames[-1] and "/lib/python3" not in frames[-1] \
        and not frames[-1].startswith("<")


def _app_failed(row: dict) -> bool:
    return any(f["module"].startswith("your app") and not f.get("preexisting") for f in row.get("failures") or [])


def measure(body: dict) -> dict:
    from lockstep.cli import _tags
    m = {"repo": body["target"], "seconds": body["seconds"], "pass": body.get("pass", 2)}
    if body.get("crash") or not body.get("plan"):
        return {**m, "crash": body.get("crash") or "no plan"}
    plan, ver = body["plan"], body.get("verify") or {}
    m["framework"] = "django" if "django" in body["scan"]["components"] else "flask"
    m["pins"] = len(body["scan"].get("components", {})) + len(body["scan"].get("outside_graph", []))
    rows = {r["n"]: r for r in (ver.get("rounds") or [{}])[-1].get("rows", [])} if ver.get("rounds") else {}
    app = ver.get("app") or {}
    m["app_found"] = app.get("settings") or ", ".join(c[0] for c in app.get("candidates") or []) or app.get("skip") or "none"
    today = rows.get(0, {})
    m["app_today"] = ("started" if today.get("app_started") and not _app_failed(today) else
                      "fails" if _app_failed(today) else "not checked")
    steps = [s for s in plan["steps"] if s.get("action") != "remove"]
    m["deploys"], m["code_changes"] = len(steps), len(plan["steps"]) - len(steps)
    c = {k: 0 for k in ("declared", "verified", "claimed", "app_started", "app_fails", "app_not_checked",
                        "false_claims", "carried_over", "your_code", "unchecked_python", "judged")}
    false = []
    seen: set = set()  # failures an earlier deploy already had (flagged or not): one false claim at most per failure

    def keys(r: dict) -> set:
        return {(f.get("package"), f["error"].split(" (/")[0][:120]) for f in r.get("failures") or [] if not f.get("preexisting")} \
            | ({("install", r.get("package") or (r.get("detail") or "").split(" doesn't build")[0][:80])}
               if r.get("status") == "install-failed" else set())  # not the detail: it names a random build dir
    for s in sorted(plan["steps"], key=lambda s: s["n"]):
        r = rows.get(s["n"], {})
        new = keys(r) - seen
        old = keys(r) & seen
        seen |= keys(r)
        if s.get("action") == "remove":
            continue
        tags = [t.split(" (")[0].split(":")[0] for t in _tags(s)]
        declared = not ({"TEST", "UNVERIFIED", "BLOCKED"} & set(tags))
        verified = r.get("status") == "ok"
        c["declared"] += declared
        c["verified"] += verified
        if not (declared or verified):
            continue
        c["claimed"] += 1
        c["judged"] += r.get("status") in ("ok", "fails", "install-failed")  # verify installed it, or tried to
        pkg_fail = r.get("status") in ("fails", "install-failed") and not r.get("preexisting_only") and any(
            not f.get("preexisting") and not f["module"].startswith("your app") for f in r.get("failures") or []) \
            or r.get("status") == "install-failed" and not r.get("preexisting_only")
        if _app_failed(r):
            c["app_fails"] += 1
        elif r.get("app_started"):
            c["app_started"] += 1
        else:
            c["app_not_checked"] += 1
            c["unchecked_python"] += "can't provide Python" in (r.get("detail") or "")
        own = [f for f in r.get("failures") or [] if not f.get("preexisting") and f["module"].startswith("your app")
               and _own_code(f)]
        if (_app_failed(r) or pkg_fail) and not new and old:
            c["carried_over"] += 1
        elif _app_failed(r) and own and "BREAKING" in tags and not pkg_fail:
            c["your_code"] += 1  # the app's own code at a BREAKING deploy: the change the badge says to make
        elif _app_failed(r) or pkg_fail:
            c["false_claims"] += 1
            f = next((f for f in r.get("failures") or [] if not f.get("preexisting")), None)
            false.append(f"step {s['n']}: " + (f"{f['module']}: {f['error'].split(' (/')[0][:140]}" if f else (r.get("detail") or "")[:140]))
    return {**m, **c, "false": false}


def table(raw: Path) -> None:
    order = [line.split("#")[0].strip() for line in (ROOT / "proof" / "claim-sweep" / "repos.txt").read_text().splitlines()]
    bodies = {json.loads(p.read_text())["target"]: json.loads(p.read_text()) for p in raw.glob("*.json")}
    res = [measure(bodies[t]) for t in order if t in bodies]
    (ROOT / "proof" / "claim-sweep" / "results.json").write_text(json.dumps(res, indent=1) + "\n")
    keys = ("deploys", "code_changes", "declared", "verified", "claimed", "app_started", "app_fails", "app_not_checked",
            "unchecked_python", "judged", "false_claims", "your_code", "carried_over")
    tot = {k: sum(r.get(k, 0) for r in res) for k in keys}
    print("| Repo, at | App | `check` | Deploys | Declared | Verified | Claimed | App starts | App fails | Not checked | "
          "False claims | Your code (BREAKING) | Carried over |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in res:
        name = f"`{r['repo']}`" + (" (first pass)" if r.get("pass") == 1 else "")
        if r.get("crash"):
            print(f"| {name} | | {r['seconds']} s | crash: {r['crash'][-120:]} | | | | | | | | | |")
            continue
        print(f"| {name} | {r['framework'].title()} | {r['seconds']} s | {r['deploys']}"
              + (f" (+{r['code_changes']} code)" if r["code_changes"] else "")
              + f" | {r['declared']} | {r['verified']} | {r['claimed']} | {r['app_started']} | {r['app_fails']} | "
              f"{r['app_not_checked']}" + (f" ({r['unchecked_python']} old Python)" if r["unchecked_python"] else "")
              + f" | {r['false_claims']}" + (f": {r['false'][0][:150]}" if r["false"] else "") + f" | {r['your_code']} | {r['carried_over']} |")
    checked = tot["app_started"] + tot["app_fails"]
    print(f"| **Total** | | | {tot['deploys']} (+{tot['code_changes']} code) | {tot['declared']} | {tot['verified']} | "
          f"{tot['claimed']} | {tot['app_started']} | {tot['app_fails']} | {tot['app_not_checked']} | {tot['false_claims']} | "
          f"{tot['your_code']} | {tot['carried_over']} |")
    print(json.dumps({**tot, "app_checked": checked,
                      "app_start_rate": round(100 * tot["app_started"] / checked) if checked else None,
                      "false_claim_rate_of_judged": round(100 * tot["false_claims"] / tot["judged"], 1) if tot["judged"] else None}))


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(Path(sys.argv[2]), Path(sys.argv[3]))
    else:
        table(Path(sys.argv[2]))
