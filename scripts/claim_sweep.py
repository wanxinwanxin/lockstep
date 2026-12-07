"""The claim sweep: does a step the plan calls safe actually start the app?

  .venv/bin/python scripts/claim_sweep.py run proof/claim-sweep/repos.txt <raw dir>    # lockstep check, one at a time
  .venv/bin/python scripts/claim_sweep.py table <raw dir>                              # proof/claim-sweep/results.json
  .venv/bin/python scripts/claim_sweep.py table <raw dir> proof/claim-sweep/outside-repos.txt proof/claim-sweep/results-outside.json

`run` waits for more than 3.5 GB of available memory, a 1-minute load under 6, no other project's sweep (any
`sweep-` process) and no headless browser before each repo, and stops one cleanly if memory drops under 2 GB, to run
it again later: the machine is shared.

`run` calls `lockstep check <repo> --json` for each repo (its own 10-minute limit; the store is copied, never
changed) and keeps each raw result. `table` counts, per repo, over the plan's deploys (a "replace or remove" deploy is
a code change, counted apart), as `check` itself labels them (lockstep/cli.py step_verdicts):

- no badge: what the plan calls safe (no BREAKING, MAJOR, TEST, UNVERIFIED or BLOCKED badge; LOCKSTEP is an order);
  every other deploy is flagged, its badge saying test it;
- safe: no badge, and verify installed it, imported every package and started the project's own app there (Flask: its
  app or create_app(), and db.create_all() on SQLite; Django: its settings, django.setup(), its urls, Django's system
  checks as manage.py check runs them, and its apps' template tags);
- unverified: no badge, but verify couldn't start the app there (no build of the step's Python on this machine, the
  stack as it is already failing or not installing here, a pin that doesn't build here);
- the weaker smoke check verify records per step (every pin installed and every package imported; for Django the
  pinned apps set up in a minimal project with Django's system checks): measured at every deploy where it passed and
  the app's own check ran too, where the app started or failed (a break it missed, listed in "smoke_missed"). Tried as
  a level of check's, "smoke-checked", in the eighth run, and dropped on that measure;
- false claim: a deploy with no badge whose app fails, or whose packages fail to install or import, for a cause the
  plan brought, the first time that failure appears. The same failure first seen at an earlier, flagged deploy is
  carried over (markdown 2.6.6 still not building on Python 3.12 two deploys after the flagged Python 3.12 deploy; or
  veryacademy's views importing `force_text` after its Django 4.0 deploy, flagged BREAKING, until that code changes);
- at the deploys with a MAJOR badge alone: the app starts; it fails, or a package fails to install or import (not the
  way the stack as it is already does); or neither was checked.

Each results file also keeps the count used until Dec 5, for comparison: "claimed" (no TEST, UNVERIFIED or BLOCKED
badge, or installed by verify, so MAJOR and BREAKING deploys and those verify couldn't check were in it), its app
starts and false claims.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


# This VM is shared: start a repo only with 3.5 GB available, and stop it (to run again later) under 2 GB. A check
# itself takes 1 to 1.5 GB, so a stop line just under the start line (3 GB) made it stop itself.
START_MB, STOP_MB = 3500, 2000
# and only with the 1-minute load under 6 (2 cores): that busy, installs run into their time limits and fewer steps
# get checked
START_LOAD = 6.0


def _available_mb() -> int:
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) // 1024
    return 1 << 20


def _busy() -> bool:
    """Another project's sweep is running (it has the machine first), or this sweep is paused (a .sweep-pause file)."""
    if (ROOT / ".sweep-pause").exists():
        return True
    # any other project's sweep (sweep-random, sweep-date, ...), never this one's own checks
    res = subprocess.run(["pgrep", "-af", "sweep-"], capture_output=True, text=True)
    if any("hack-relate" not in line and "claim_sweep" not in line for line in res.stdout.splitlines()):
        return True
    # or a headless browser (another project's checks or video take): installs beside it run into their time limits
    res = subprocess.run(["pgrep", "-f", "[c]hrome-headless|[c]hromium"], capture_output=True, text=True)
    return bool(res.stdout.strip())


def run(listing: Path, raw: Path) -> None:
    import os
    import signal
    raw.mkdir(parents=True, exist_ok=True)
    for line in listing.read_text().splitlines():
        target = line.split("#")[0].strip()
        if not target:
            continue
        out = raw / (target.replace("/", "__").replace("@", "__") + ".json")
        while not out.exists():
            while _available_mb() < START_MB or os.getloadavg()[0] >= START_LOAD or _busy():
                time.sleep(60)
            print(f"{time.strftime('%H:%M')} {target}: start ({_available_mb()} MB available, "
                  f"load {os.getloadavg()[0]:.1f})", flush=True)
            t0 = time.monotonic()
            # to files, not pipes: a result is often bigger than a pipe holds (babybuddy's: 460 KB), and a check
            # writing into a full pipe nobody reads until it exits waits forever
            out_f, err_f = out.with_suffix(".stdout"), out.with_suffix(".stderr")
            with open(out_f, "w") as so, open(err_f, "w") as se:
                proc = subprocess.Popen([str(ROOT / ".venv" / "bin" / "lockstep"), "check", target, "--json"],
                                        stdout=so, stderr=se, text=True, start_new_session=True)
            stopped = None
            while proc.poll() is None:
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    pass
                if proc.poll() is None and (_available_mb() < STOP_MB or time.monotonic() - t0 > 900):
                    stopped = "memory" if _available_mb() < STOP_MB else "time"
                    os.killpg(proc.pid, signal.SIGINT)  # lets check remove its throwaway store and venvs
                    try:
                        proc.wait(timeout=60)
                    except subprocess.TimeoutExpired:
                        os.killpg(proc.pid, signal.SIGKILL)
            stdout, stderr = out_f.read_text(), err_f.read_text()
            out_f.unlink(missing_ok=True)
            err_f.unlink(missing_ok=True)
            if stopped == "memory":
                # CLAIM_SWEEP_NO_RETRY: a stop is final (the shared VM's rule after a second stop), the next repo goes on
                again = not os.environ.get("CLAIM_SWEEP_NO_RETRY")
                print(f"{time.strftime('%H:%M')} {target}: stopped, memory under {STOP_MB} MB; "
                      + ("again when there is room" if again else "not retried"), flush=True)
                if again:
                    continue
                break
            body = {"crash": "no result within 15 minutes"} if stopped else \
                json.loads(stdout) if stdout.strip().startswith("{") else \
                {"crash": (stderr or stdout).strip()[-600:], "code": proc.returncode}
            if "rate limit" in body.get("crash", ""):
                # the GitHub API's 60 an hour without a token is this machine's, shared with other projects: wait
                # for it to reset and run the repo again, never record it as the repo's result
                print(f"{time.strftime('%H:%M')} {target}: GitHub API rate limit; again in 10 minutes", flush=True)
                time.sleep(600)
                continue
            if "Traceback (most recent call last)" in stderr and not body.get("crash"):
                # a traceback printed beside a finished result is still one a user sees (the crash sweep counts it)
                body["stderr_traceback"] = stderr[stderr.index("Traceback (most recent call last)"):][-3000:]
            body["target"], body["seconds"] = target, round(time.monotonic() - t0)
            out.write_text(json.dumps(body))
            print(f"{time.strftime('%H:%M')} {target}: {body['seconds']} s"
                  + (f"  CRASH {body['crash'][:200]}" if body.get("crash") else "")
                  + ("  TRACEBACK in stderr" if body.get("stderr_traceback") else ""), flush=True)


def _own_code(f: dict) -> bool:
    """The failing line is the app's own (the traceback's innermost frame is outside site-packages and the stdlib)."""
    import re
    frames = re.findall(r'File "([^"]+)"', f.get("traceback") or "")
    return bool(frames) and "site-packages" not in frames[-1] and "/lib/python3" not in frames[-1] \
        and not frames[-1].startswith("<")


def _why_unverified(r: dict) -> str:
    """Why a deploy with no badge is unverified: no build of its Python here; it fails or doesn't install the way the
    stack as it is already does; this machine can't build or install it in time; it installed and imported, but the
    app didn't start (settings, services or a module the requirements don't provide); or something else."""
    detail = r.get("detail") or ""
    if "can't provide Python" in detail:
        return "python"
    if r.get("preexisting_only"):
        return "as_today"
    if r.get("status") in ("unchecked", "install-failed") and re.search(
            r"doesn't build on this machine|no wheel|can't build|took longer than|too many packages", detail):
        return "machine"
    if r.get("status") == "ok" and r.get("skipped"):
        # installed without a pin this machine can't build (left out, named): liangliangyy/DjangoBlog's app can't load
        # MySQLdb once mysqlclient is left out, so whether it starts there wasn't checked here
        return "machine"
    if r.get("status") == "ok":
        return "app"
    return "other"


def _app_failed(row: dict) -> bool:
    return any(f["module"].startswith("your app") and not f.get("preexisting") for f in row.get("failures") or [])


def measure(body: dict) -> dict:
    from lockstep.cli import HEDGES, _tags, step_verdicts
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
                        "false_claims", "carried_over", "your_code", "unchecked_python", "judged",
                        "unbadged", "safe", "unverified", "unbadged_fails", "unbadged_carried", "flagged",
                        "major", "major_app_started", "major_app_fails", "major_not_checked",
                        "unverified_python", "unverified_as_today", "unverified_machine", "unverified_app",
                        "unverified_other", "smoke_unbadged", "smoke_passed", "smoke_app_started", "smoke_app_fails")}
    verdict = step_verdicts(plan["steps"], list(rows.values())) if rows else {}
    false, smoke_missed = [], []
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
        # what the plan calls safe: no badge (LOCKSTEP aside). Safe once verify started the app there; unverified where
        # it couldn't; a false claim where the app or a package fails for a cause the plan brought (first seen there)
        hedged = bool(set(HEDGES) & set(tags))
        app_fails, new_fail = _app_failed(r), bool(new)
        pkg_bad = r.get("status") in ("fails", "install-failed") and not r.get("preexisting_only")
        smoke = r.get("smoke") or {}
        if smoke.get("passed"):  # the weaker check passed: what did the app's own check say, where it ran?
            c["smoke_passed"] += 1
            if app_fails:
                c["smoke_app_fails"] += 1
                f = next((f for f in r.get("failures") or [] if f["module"].startswith("your app")), {})
                smoke_missed.append(f"step {s['n']}: {f.get('module', '')}: {f.get('error', '').split(' (/')[0][:140]}")
            elif r.get("app_started"):
                c["smoke_app_started"] += 1
        if not hedged:
            c["unbadged"] += 1
            c["safe"] += verdict.get(s["n"]) == "safe"
            c["unverified"] += verdict.get(s["n"]) == "unverified"
            # where the app didn't start but the smoke check passed: what the dropped level would have called smoke-checked
            c["smoke_unbadged"] += verdict.get(s["n"]) == "unverified" and r.get("status") == "ok" and bool(smoke.get("passed"))
            if verdict.get(s["n"]) == "unverified":
                c["unverified_" + _why_unverified(r)] += 1
            if (app_fails or pkg_bad) and not new_fail and old:
                c["unbadged_carried"] += 1
            elif app_fails or pkg_bad:
                c["unbadged_fails"] += 1
        else:
            c["flagged"] += 1
        if "MAJOR" in tags and not {"TEST", "UNVERIFIED", "BLOCKED", "BREAKING"} & set(tags):
            c["major"] += 1  # a MAJOR badge alone: "read the changelog"
            broke = app_fails or pkg_bad  # the app, or a package it installs: either is the deploy failing
            c["major_app_fails"] += broke
            c["major_app_started"] += bool(r.get("app_started")) and not broke
            c["major_not_checked"] += not broke and not r.get("app_started")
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
    return {**m, **c, "false": false, "smoke_missed": smoke_missed}


def table(raw: Path, listing: Path | None = None, results: Path | None = None) -> None:
    listing = listing or ROOT / "proof" / "claim-sweep" / "repos.txt"
    order = [line.split("#")[0].strip() for line in listing.read_text().splitlines()]
    bodies = {json.loads(p.read_text())["target"]: json.loads(p.read_text()) for p in raw.glob("*.json")}
    res = [measure(bodies[t]) for t in order if t in bodies]
    (results or ROOT / "proof" / "claim-sweep" / "results.json").write_text(json.dumps(res, indent=1) + "\n")
    keys = ("deploys", "code_changes", "declared", "verified", "claimed", "app_started", "app_fails", "app_not_checked",
            "unchecked_python", "judged", "false_claims", "your_code", "carried_over", "unbadged", "safe", "unverified",
            "unbadged_fails", "unbadged_carried", "flagged", "major", "major_app_started", "major_app_fails",
            "major_not_checked", "unverified_python", "unverified_as_today", "unverified_machine", "unverified_app",
            "unverified_other", "smoke_unbadged", "smoke_passed", "smoke_app_started", "smoke_app_fails")
    tot = {k: sum(r.get(k, 0) for r in res) for k in keys}
    print("| Repo, at | App | `check` | Deploys | No badge | Safe | Unverified | False claims | Carried over | Flagged | "
          "MAJOR alone: app starts / fails / not checked |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in res:
        name = f"`{r['repo']}`" + (" (first pass)" if r.get("pass") == 1 else "")
        if r.get("crash"):
            print(f"| {name} | | {r['seconds']} s | crash: {r['crash'][-120:]} | | | | | | | |")
            continue
        print(f"| {name} | {r['framework'].title()} | {r['seconds']} s | {r['deploys']}"
              + (f" (+{r['code_changes']} code)" if r["code_changes"] else "")
              + f" | {r['unbadged']} | {r['safe']} | {r['unverified']} | {r['unbadged_fails']}"
              + (f": {r['false'][0][:150]}" if r["unbadged_fails"] and r["false"] else "")
              + f" | {r['unbadged_carried']} | {r['flagged']} | {r['major_app_started']} / {r['major_app_fails']} / "
              f"{r['major_not_checked']} |")
    print(f"| **Total** | | | {tot['deploys']} (+{tot['code_changes']} code) | {tot['unbadged']} | {tot['safe']} | "
          f"{tot['unverified']} | {tot['unbadged_fails']} | {tot['unbadged_carried']} | {tot['flagged']} | "
          f"{tot['major_app_started']} / {tot['major_app_fails']} / {tot['major_not_checked']} |")
    print(f"smoke check: {tot['smoke_unbadged']} deploys with no badge where it alone passed (the app didn't start); at "
          f"every deploy where it passed ({tot['smoke_passed']}) and the app's own check ran too: the app started at "
          f"{tot['smoke_app_started']}, failed at {tot['smoke_app_fails']}")
    for r in res:
        for x in r.get("smoke_missed") or []:
            print(f"  smoke passed, app failed: {r['repo']} {x}")
    print(json.dumps(tot))


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(Path(sys.argv[2]), Path(sys.argv[3]))
    else:  # table <raw dir> [<repo list> <results file>]: the judge's repos are tabled apart from the held-out 20
        table(Path(sys.argv[2]), *(Path(x) for x in sys.argv[3:5]))
