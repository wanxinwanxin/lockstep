"""lockstep: the upgrade order your stack can actually take, and why.

  lockstep stacks                            stacks in the store
  lockstep status priya-shop                 what is past end of life, what conflicts
  lockstep why priya-shop django=5.2         what blocks a target release, and what unblocks it
  lockstep plan priya-shop --save            the safe order of upgrades, saved into the graph
  lockstep steps priya-shop                  the saved plan and its progress
  lockstep done priya-shop 1                 mark step 1 done and move the stack forward
  lockstep scan owner/repo@ref --save        read a project (local dir or GitHub) into a stack
  lockstep traps                             upgrades anywhere in the graph that force a lockstep deploy
  lockstep query "MATCH ..."                 any Cypher against the store
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

from . import api
from . import clock
from . import graph as G
from .catalog import ROOT, STORE_DIR

EXAMPLES_DIR = ROOT / "examples"
_TTY = sys.stdout.isatty()


def _c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if _TTY else text


def bold(t): return _c("1", t)
def dim(t): return _c("2", t)
def red(t): return _c("31", t)
def green(t): return _c("32", t)
def yellow(t): return _c("33", t)
def cyan(t): return _c("36", t)


def _date(s: str | None) -> dt.date | None:
    return dt.date.fromisoformat(s) if s else None


def _print_json(data) -> None:
    print(json.dumps(api._clean(data), indent=2, ensure_ascii=False))


# --------------------------------------------------------------------------

def cmd_fetch(args) -> None:
    from .fetch import fetch_all
    fetch_all(args.only)
    print(green("fetched into data/raw/"))


def cmd_build(args) -> None:
    from .build import build_store
    from .stack import load_stack

    counts = build_store(Path(args.store))
    print(green("built ") + f"{args.store}: " + ", ".join(f"{v} {k}" for k, v in counts.items()))
    if args.no_examples:
        return
    until = _date(args.until) or api.default_until()
    with G.open_store(args.store) as conn:
        for path in sorted(EXAMPLES_DIR.glob("*.yml")):
            st = load_stack(path)
            G.save_stack(conn, st)
            print(f"  stack {st.name} from {path.relative_to(ROOT)}")
            if args.plans:
                plan = api.plan_object(conn, st, until, {})
                checks = api.checked_plan(conn, plan, st)  # precomputed, so the explorer can show each step's pin checks
                api._save_plan(conn, plan, checks)
                blocked = [n for n, c in checks["steps"].items() if c["resolver"]["status"] == "blocked"]
                unrun = [n for n, c in checks["steps"].items() if c["resolver"]["status"] == "unchecked"]
                print(f"  plan for {st.name}: {len(plan.steps)} steps (goal date {until.isoformat()}); resolver: "
                      + (f"blocked at {blocked}" if blocked else f"not run at {unrun}" if unrun else "uv finds versions at every step"))


def cmd_stacks(args) -> None:
    rows = api.stacks(args.store)
    if args.json:
        return _print_json(rows)
    for r in rows:
        plan = f", saved plan: {r['plan_steps']} steps" if r["plan_steps"] else ""
        print(f"{bold(r['name'])}  {dim(r['description'] or '')}  ({r['components']} components{plan})")


def cmd_add_stack(args) -> None:
    from .stack import load_stack
    st = load_stack(args.file)
    with G.open_store(args.store) as conn:
        G.save_stack(conn, st)
    extra = f", {len(st.unknown)} outside the graph" if st.unknown else ""
    print(green("saved ") + f"stack {st.name} ({len(st.components)} components{extra})")


def _sets(text: str | None) -> dict[str, str]:
    out = {}
    for part in (text or "").split(","):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip().lower()] = v.strip()
    return out


def cmd_scan(args) -> None:
    ex = [x.strip() for x in (args.exclude or "").split(",") if x.strip()]
    sets = _sets(args.set)
    res = api.scan(args.path, name=args.name, save=args.save, store=args.store, exclude=ex, components=sets)
    if args.write:
        from .scan import scan_project
        Path(args.write).write_text(scan_project(args.path, name=args.name, exclude=ex, components=sets).to_yaml())
    if args.json:
        return _print_json(res)
    print(bold(f"stack {res['name']}") + dim(f"  (from {res['source']})"))
    aside = set(res.get("set_aside") or [])  # development-only: listed apart, never as the stack's own (a reviewer)
    for p, c in res["components"].items():
        if p in aside:
            continue
        extra = dim(" (from the OS packages)") if c["provided_by"] == "os" else ""
        if c.get("pinned"):  # pytz 2020.1 sits in the graph's "2020.4" node (releases 2020.1 to 2020.4)
            extra += dim(f" (in the graph's {c['cycle']} node, the releases up to {c['cycle']} that declare the same)")
        print(f"  {p:<22} {c.get('pinned') or c['cycle']}{extra}")
    for p, c in res.get("outside_graph", {}).items():
        if p in aside:
            continue
        print(f"  {p:<22} {c['cycle']}" + yellow("  outside the graph: a plan's first step moves it in (UNVERIFIED)"))
    if aside:
        both = {**res.get("outside_graph", {}), **res["components"]}
        print("  set aside (development-only, not planned): "
              + ", ".join(f"{p} {both[p].get('pinned') or both[p]['cycle']}" for p in sorted(aside)))
    for n in res["notes"]:
        print(dim(f"  note: {n}"))
    if res["saved"]:
        print(green("saved ") + f"stack {res['name']} to the store" + dim(f"  (next: lockstep plan {res['name']})"))
    elif args.save:
        print(red("not saved: ") + "nothing in this project is in the graph's catalog")
    if args.write:
        print(green("wrote ") + args.write)


def cmd_status(args) -> None:
    res = api.status(args.stack, _date(args.on), args.store)
    if args.json:
        return _print_json(res)
    print(bold(args.stack) + dim(f" on {res['on']}"))
    for r in res["components"]:
        eol = r["effective_eol"]
        if r["past_eol"]:
            mark, when = red("✗ end of life"), eol
        elif eol:
            mark, when = green("✓ supported"), f"until {eol}"
        else:
            mark, when = dim("· no end-of-life date"), ""
        note = ""
        if r["patched_by"] and r["upstream_eol"] and eol and r["upstream_eol"] < eol:
            note = dim(f"  (upstream ended {r['upstream_eol']}; {r['patched_by']} patches it until {eol})")
        elif r.get("component") == "universe":
            note = dim("  (from the OS's universe repository: community-maintained, so the OS's support doesn't extend it)")
        print(f"  {r['title']:<24} {r['cycle']:<7} {mark} {when}{note}")
    for u in res.get("outside_graph", []):
        print(f"  {u['product']:<24} {u['cycle']:<7} " + yellow("? " + u["note"]))
    if res["unverified_pairs"]:
        print(bold("\nPairs the graph does not vouch for") + dim(" (they run today, so the planner tolerates them):"))
        for c in res["unverified_pairs"]:
            print(f"  {c['release']} × {c['conflicts_with']}: declares {c['requires']} ({c['evidence']})")


def cmd_prove(args) -> None:
    """Relate checks every saved step of a plan: one Cypher query per step (lockstep/graph.py PROVE_STEP)."""
    res = api.prove(args.stack, args.store)
    if args.json:
        return _print_json(res)
    print(bold(f"Prove {res['plan']} in Relate") + dim("  each saved step: every REQUIRES edge between its releases, "
                                                         "met by a COMPATIBLE_WITH edge?"))
    for s in res["steps"]:
        parts = [f"{s['met']} by COMPATIBLE_WITH"] + ([f"{s['runs_today']} run together today"] if s["runs_today"] else []) \
            + ([f"{s['undeclared_flagged']} UNDECLARED, flagged TEST"] if s["undeclared_flagged"] else [])
        ok = s["edges"] - len(s["unmet"])
        line = f"  {s['n']:>3}. {s['summary']}"
        if len(line) > 71:  # a long summary whole on its own line, the result under it, never cut
            print(line)
            line = ""
        print(f"{line:<72} " + (green(f"{ok} of {s['edges']} met") if not s["unmet"] else red(f"{ok} of {s['edges']} met"))
              + dim(f"  ({', '.join(parts)}; {s['ms']:.0f} ms)"))
        for u in s["unmet"]:
            print(f"        {red('unmet:')} {u['release']} requires {u['spec']}, and the stack has {u['requires']}: {u['why']}")
        if args.verbose and s["evidence"]:
            print(dim(f"        evidence: {', '.join(s['evidence'])}"))
    print()
    if res["holds"]:
        print(green(f"Every step holds: {res['edges']} requirement edges checked in Relate, none unmet")
              + dim(f" ({res['ms']:.0f} ms). The query: docs/cypher.md#prove-a-plan (lockstep prove {args.stack} --json "
                    "shows it)"))
    else:
        bad = [s["n"] for s in res["steps"] if s["unmet"]]
        print(red(f"Unmet at step{'s' if len(bad) > 1 else ''} {', '.join(map(str, bad))}: the saved plan doesn't hold in "
                  "the graph as it is now (re-plan: lockstep plan " + args.stack + " --save)"))
        raise SystemExit(1)


def cmd_why(args) -> None:
    res = api.why(args.stack, args.target, args.store)
    if args.json:
        return _print_json(res)
    head = red("blocked") if res["blocked"] else green("not blocked")
    print(bold(res["target"]) + f" on stack {args.stack}: {head}")
    for c in res["constraints"]:
        ok = green("✓") if c["satisfied"] else red("✗")
        print(f"  {ok} needs {c['requires']}; you run {c['title']} {c['current']}" + dim(f"  [{c['evidence']}] {c['source']}"))
        if not c["satisfied"]:
            routes = res["os_routes"].get(c["product"])
            if routes:
                r0 = routes[0]
                print(f"      your {c['title']} comes from the OS: {r0['os_product'].capitalize()} {r0['os_cycle']} is the first "
                      f"release that ships {c['title']} {r0['ships']} ({r0['package']})")
            elif c["works_with"]:
                print(f"      works with {c['title']} {', '.join(c['works_with'])}")
    for r in res.get("shipped_by", []):
        if r["os_release"] and not r["current_os"]:
            print(f"  {red('✗')} your stack takes it from {r['stack_os']}; it ships with {r['os_release']} ({r['package']})"
                  + dim(f"  {r['source']}"))
            break
    else:
        if res.get("shipped_by") and not any(r["os_release"] for r in res["shipped_by"]):
            print(f"  {red('✗')} your stack takes it from {res['shipped_by'][0]['stack_os']}, and no release of that OS ships it")
    broke = [d for d in res["dependents"] if not d["still_ok"]]
    if broke:
        print(bold("  and moving to it would break:"))
        for d in broke:
            print(f"  {red('✗')} {d['release']} declares {d['requires']}" + dim(f"  [{d['evidence']}] {d['source']}"))
    patched = [d for d in res["dependents"] if d.get("note")]
    if patched:
        print(bold("  still ok only at a newer patch than you pin:"))
        for d in patched:
            print(f"  {yellow('!')} {d['release']}: {d['note']}")
    if res["blocked"]:
        product, cycle = api.parse_target(args.target)
        print(dim(f"\n  run: lockstep plan {args.stack} --target {product}={cycle}"))


class _Heartbeat:
    """When stderr isn't a terminal (a log file, CI), a line about every `every` seconds: what is running and for how
    long. A reviewer's check of dribdat/dribdat was stopped by the memory guard after about 5 minutes, before any plan
    was printed, and its log was empty. On a terminal the one-line status does it, so this writes nothing there."""

    def __init__(self, command: str, every: float = 10.0):
        import threading
        import time
        self.command, self.every, self.phase = command, every, ""
        self.t0 = self.since = time.monotonic()
        self._stop = threading.Event()
        self._thread = None
        if not sys.stderr.isatty():
            self._thread = threading.Thread(target=self._run, daemon=True)
            self._thread.start()

    def set(self, phase: str) -> None:
        import time
        if phase != self.phase:
            self.phase, self.since = phase, time.monotonic()

    def _run(self) -> None:
        import time
        while not self._stop.wait(self.every):
            if self.phase:
                now = time.monotonic()
                try:
                    sys.stderr.write(f"  lockstep {self.command}: {self.phase} ({now - self.since:.0f} s; "
                                     f"{now - self.t0:.0f} s in all)\n")
                    sys.stderr.flush()
                except (OSError, ValueError):  # stderr closed under us: nothing to leave a trace on
                    return

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=1)


def cmd_plan(args) -> None:
    beat = _Heartbeat("plan")

    def progress(text: str) -> None:  # one line on a terminal, overwritten as it goes; when piped, the heartbeat's
        beat.set(text)
        if sys.stderr.isatty():
            sys.stderr.write(f"\r\033[K  {text}…")
            sys.stderr.flush()
    beat.set("planning")
    try:
        res = api.plan(args.stack, _date(args.until), args.target, args.save, args.store, jump=args.jump,
                       check=False if args.no_check else None, progress=progress, budget=args.budget)
    finally:
        beat.stop()
    if sys.stderr.isatty():
        sys.stderr.write("\r\033[K")
    if args.json:
        return _print_json(res)
    print(bold(f"Plan for {res['stack']}") + dim(f"  goal: {res['goal']}"))
    for n in res.get("assumed", []):  # the Python the plan starts from is the scan's assumption: said first
        print(yellow("  Python assumed: ") + n.split(": assumed ", 1)[-1])
    if not res["steps"] and not res["problems"]:
        if res.get("behind"):
            print(f"  nothing past end of life to move; not planned: "
                  + ", ".join(f"{b['title']} {b['cycle']} (newest {b['newest']})" for b in res["behind"]) + " (see the notes)")
        else:
            caveat = " for what the graph covers (see the notes)" if res.get("notes") else ""
            print(green(f"  nothing to do: the stack already meets the goal{caveat}"))
    track = None
    seen: dict = {}
    for s in res["steps"]:
        if s["track"] != track:
            track = s["track"]
            print(cyan(f"\n  [{track}]"))
        r = s.get("resolver") or {}
        tags = _tags(s)
        tag = "".join(("  " + (yellow(t) if t == "LOCKSTEP" else red(t))) for t in tags)
        print(f"  {bold(str(s['n']) + '.')} {s['summary']}{tag}")
        print(f"      {green('do:')} {_do_line(s)}")
        for b in s.get("bumps", []) if args.verbose else []:
            print(f"      {yellow('raised:')} {b['text']}")
        for w in s["why"] if args.verbose else s["why"][:1]:
            print(f"      {dim('why:')} {w}")
        if not args.verbose and len(s["why"]) > 1:
            print(dim(f"      … {len(s['why']) - 1} more reason{'s' if len(s['why']) > 2 else ''} (-v)"))
        if r.get("status") == "blocked":
            print(f"      {red('blocked:')} uv can't install this step with your other pins: {r['detail']}")
        for c in s.get("conflicts", []):
            print(f"      {red('conflict:')} {c}")
        _print_pin_lines(s, seen, args.verbose)
        if args.verbose:
            for w in s["safe"]:
                print(f"      {dim('declared:')} {w}")
            if r.get("status") == "ok":
                print(f"      {dim('resolver:')} uv finds a version for every pin (nothing installed or imported)"
                      + (f" (left out: {', '.join(r['left_out'])})" if r.get("left_out") else ""))
            elif r.get("status") in ("unchecked", "skipped") and r.get("detail"):
                print(f"      {dim('resolver:')} not run: {r['detail']}")
    for n in res.get("notes", []):
        print(yellow(f"  note: {n}"))
    for p in res["problems"]:
        print(red(f"  problem: {p}"))
    if res["end"]:
        changed = [r for p, r in res["end"].items() if res["start"].get(p) != r]
        if changed:
            print(bold("\n  Result: ") + ", ".join(changed))
    if res["saved_as"]:
        print(green(f"\n  saved as {res['saved_as']}") + dim(f"  (lockstep steps {res['stack']}; lockstep done {res['stack']} 1)"))
    elif res["steps"]:
        print(dim("\n  add --save to store the plan in the graph"
                  + ("" if args.verbose else ", -v to see what the packages declare at each step")))


# One vocabulary, the explorer's too (web/app.js): the badges BREAKING, MAJOR, TEST (reasons), UNVERIFIED, BLOCKED,
# and LOCKSTEP, a label (several packages in one deploy: an order, not a risk)
def _tags(s: dict) -> list[str]:
    r = s.get("resolver") or {}
    texts = [t["text"] if isinstance(t, dict) else t for t in s.get("outside_test") or []]
    test = [w for w, on in (("undeclared pair", s.get("untested")),
                            ("ruled out by its requirements", s.get("outside_conflicts")),
                            ("pins outside the graph", any("(set aside)" not in t and "(lock file)" not in t for t in texts)),
                            ("set-aside pins", any("(set aside)" in t for t in texts)),
                            ("a lock-file package", any("(lock file)" in t for t in texts))) if on]
    return [t for t, on in (
        ("BLOCKED: " + (", ".join(r.get("conflict") or []) or "see below"), r.get("status") == "blocked"),
        ("LOCKSTEP", s.get("lockstep")), ("BREAKING", s.get("breaking")), ("MAJOR", s.get("major")),
        (f"TEST ({', '.join(test)})", test), ("UNVERIFIED", s.get("unverified"))) if on]


HEDGES = ("BREAKING", "MAJOR", "TEST", "UNVERIFIED", "BLOCKED")


def step_verdicts(steps: list[dict], rows: list[dict]) -> dict[int, str]:
    """Each deploy's verdict once verify ran. "safe" only with no badge (LOCKSTEP aside) where verify installed it,
    imported every package and started the app (Django: through manage.py check and its template tags; Flask:
    db.create_all() too, on SQLite); "fails" where verify found a failure the plan brought; "flagged" where a badge says
    to test it (MAJOR: a major release can break what starting the app doesn't reach); "unverified" with no badge where
    verify couldn't start the app (or check the step at all): not safe until tested. A weaker "smoke-checked" level for
    those (verify's `smoke` per step) was measured in the eighth claim sweep and dropped: where it passed and the app's
    own check ran, the app failed at 9 of 60 deploys, its own code using what the step removed. A "replace or remove"
    deploy is a code change: "code"."""
    by = {r["n"]: r for r in rows}
    out = {}
    for s in steps:
        r = by.get(s["n"]) or {}
        a = r.get("app_started") or {}
        tags = {t.split(" (")[0].split(":")[0] for t in _tags(s)}
        if s.get("action") == "remove":
            out[s["n"]] = "code"
        elif r.get("status") in ("fails", "install-failed") and not r.get("preexisting_only"):
            out[s["n"]] = "fails"
        elif tags & set(HEDGES):
            out[s["n"]] = "flagged"
        elif r.get("status") == "ok" and a and not a.get("db_failed") and not a.get("modules_failed") \
                and (a.get("kind") != "django" or a.get("complete")):
            out[s["n"]] = "safe"
        else:
            out[s["n"]] = "unverified"
    return out


def _carried_from(steps: list[dict], rows: list[dict]) -> dict[int, int]:
    """Steps whose every failure an earlier step already had (as the claim sweep counts "carried over"): {step: the
    step where its failure first appeared}. A failure is the package and its error, or the package that didn't build."""
    by = {r["n"]: r for r in rows}
    first: dict = {}
    out = {}
    for s in sorted(steps, key=lambda s: s["n"]):
        r = by.get(s["n"]) or {}
        keys = {(f.get("package"), (f.get("error") or "").split(" (/")[0][:120]) for f in r.get("failures") or []
                if not f.get("preexisting")}
        if r.get("status") == "install-failed":
            keys.add(("install", r.get("package") or (r.get("detail") or "").split(" doesn't build")[0][:80]))
        if keys and all(k in first for k in keys):
            out[s["n"]] = min(first[k] for k in keys)
        for k in keys:
            first.setdefault(k, s["n"])
    return out


def _do_line(s: dict) -> str:
    """What to change for this deploy, in one line: the OS, runtime and database moves, then the requirement lines."""
    from .catalog import product_index
    index = product_index()
    caps = f"add {' '.join(s['caps'])} to your requirements (the stack as it is needs them; every step is checked " \
        "with them); " if s.get("caps") else ""
    if s.get("action") == "remove":
        return caps + s["summary"].replace(" first", "") + " (code and requirements), in its own deploy"
    infra = []
    moves = s.get("moves") or [{"to": t} for t in s.get("to_releases") or []]  # a saved step lists its releases
    for m in moves:
        p = m["to"].rsplit("-", 1)[0]
        kind = index.get(p, {}).get("kind")
        if kind in ("os", "runtime", "database"):  # the OS first: what it ships comes with it
            infra.append(((kind != "os"), f"{index[p].get('title', p)} {m['to'][len(p) + 1:]}"))
    infra = [t for _, t in sorted(infra, key=lambda x: x[0])]
    py = [e for e in s.get("edits", []) if "@" not in e and not e.startswith("remove ")]
    npm = [e for e in s.get("edits", []) if "@" in e]
    gone = [e[len("remove "):] for e in s.get("edits", []) if e.startswith("remove ")]
    parts = ([f"move to {', '.join(infra)}"] if infra else []) + ([f"pin {' '.join(py)}"] if py else []) \
        + ([f"npm install {' '.join(npm)}"] if npm else []) + ([f"drop {', '.join(gone)}"] if gone else [])
    parts += s.get("also") or []  # what the step needs beyond its pins (api.also_lines)
    if not parts:
        parts = ["deploy the versions above"]
    flagged = any(t.startswith(("BREAKING", "MAJOR", "TEST", "UNVERIFIED")) for t in _tags(s))
    return caps + "; ".join(parts) + ("; then test it" if flagged else "")


def _print_pin_lines(s: dict, seen: dict, verbose: bool) -> None:
    """Pins outside the graph at this step: in full the first time, then a short reference to that step."""
    if not verbose:  # one line each: which pins, not why (-v)
        locked = list(dict.fromkeys(t["text"].split(" ")[0] for t in s.get("outside_test", []) if "(lock file)" in t["text"]))
        tests = list(dict.fromkeys(t["text"].split(" ")[0] for t in s.get("outside_test", []) if "(lock file)" not in t["text"]))
        sourced: dict[str, list[str]] = {}
        for u in s.get("unchecked_pins", []):
            m = re.match(r"^(\S+): installed from (git|Mercurial|Subversion|Bazaar|a URL); not checked", u)
            if m:
                sourced.setdefault(m[2], []).append(m[1])
        silent = list(dict.fromkeys(u.split(" ")[0] for u in s.get("unchecked_pins", [])
                                    if not re.match(r"^\S+: installed from ", u)))
        if locked:
            print(f"      {red('test:')} {', '.join(locked)}, only in your lock file, {'has' if len(locked) == 1 else 'have'} a "
                  "known break on this step's Node.js (-v for what to update)")
        if tests:
            print(f"      {red('test:')} {len(tests)} pin{'s' if len(tests) > 1 else ''} the plan doesn't move {'don' if len(tests) > 1 else 'doesn'}'t declare "
                  f"what this step runs with: {', '.join(tests[:6])}{' …' if len(tests) > 6 else ''} (-v for each)")
        if silent:
            print(f"      {dim('not checked:')} {len(silent)} pin{'s say' if len(silent) > 1 else ' says'} nothing about it: "
                  f"{', '.join(silent[:6])}{' …' if len(silent) > 6 else ''}")
        for kind, names in sourced.items():
            print(f"      {dim(', '.join(dict.fromkeys(names)) + ':')} installed from {kind}; not checked")
        return
    lines = [("test:", red, t["text"]) for t in s.get("outside_test", [])] + \
            [("not checked:", dim, u) for u in s.get("unchecked_pins", [])]
    again = []
    for label, color, text in lines:
        pin = text.split(" ")[0]
        if not verbose and pin in seen and seen[pin][1] == (label, _shape(text)):
            again.append(pin)
            continue
        seen.setdefault(pin, (s["n"], (label, _shape(text))))
        print(f"      {color(label)} {text}")
    if again:
        steps = sorted({seen[p][0] for p in again})
        print(f"      {dim('as at step ' + ', '.join(map(str, steps)) + ':')} {', '.join(again)}")


def _shape(text: str) -> str:
    """A pin line without the version it is checked against, to tell a repeat from a new finding."""
    import re
    return re.sub(r"(: )?\d+(\.\d+)* is newer than it says$|, not \d+(\.\d+)*$", "", text)


def _plain(text: str) -> str:
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


def _wrapped(label: str, text: str) -> None:
    """A summary line, wrapped under its label instead of cut mid-sentence."""
    import textwrap
    lines = textwrap.wrap(text, width=104) or [""]
    print(f"  {bold(label):<{len(bold(label)) + max(1, 9 - len(label))}}{lines[0]}")
    for x in lines[1:]:
        print(" " * 11 + x)


TODAY_HEAD = "the stack as it is, with its current pins, fails on this machine too (not caused by this plan)"
TODAY_WHERE = ("if it runs where you deploy it, the difference is this machine (its time-zone database, a wheel or C "
               "library it lacks) or a dependency your pins leave free")


def _today_text(already: list[str]) -> str:
    """What the stack as it is fails on here: on this machine, with its current pins, which may not be the stack's
    doing (18F/tock read "your current stack already fails" over this machine's time-zone database). Where no cause
    names this machine, where to look."""
    return f"{TODAY_HEAD}: " + "; ".join(already) + ("" if any("likely this machine" in a for a in already)
                                                    else f"; {TODAY_WHERE}")


RETRY_BUDGET = 180.0  # check's second search, when its first fell back to a partial plan


LONGEST_SUGGESTED = 30 * 60  # seconds of planning: a longer search that would take more isn't suggested


def _budget_line(target: str, pl: dict, took: float | None, limit: float) -> str:
    """check's Budget: line, for a plan whose search ran out. The longer search it suggests says how long it would plan
    on this machine, scaled from this run's own planning time per second of budget, and past about 30 minutes it isn't
    suggested: getredash/redash's 30 s and 180 s searches took 12.6 min of planning, and the line suggested --budget 720
    --time-limit 900, about 42 minutes of planning and no time left to install."""
    used, retried = pl.get("retried") or pl.get("budget_used") or 30, pl.get("retried")
    head = f"this is a partial plan: the {used:.0f} s search ran out" + (" (after a 30 s one did)" if retried else "")
    more = max(180, int(used * 4))
    if not took:
        return head + f". A longer search may find a fuller plan, or the same one: lockstep check {target} --budget {more}."
    budgets = (pl.get("budget_used") or 30) + (retried or 0)  # the searches this plan took, in seconds of work
    est = took * more / budgets
    mins = max(1, round(est / 60))
    if est > LONGEST_SUGGESTED:
        return head + (f". A longer search (--budget {more}) would plan for about {mins} min on this machine, scaled "
                       f"from this one's {took / 60:.1f} min, so none is suggested.")
    room = max(900, -(-int(est + limit) // 60) * 60)  # its planning, then the limit given for installing, in whole minutes
    return head + (f". A longer search may find a fuller plan, or the same one: lockstep check {target} --budget {more} "
                   f"--time-limit {room} (about {mins} min of planning on this machine).")


def _limit_line(cut: list[dict], limit: float, planned: float | None, target: str, name: str) -> str:
    """check's Limit: line. --time-limit stops new installs, not planning: getredash/redash's check took 12.8 min,
    nearly all of it scanning and planning, nothing was installed, and the line read "stopped at the 10 min limit"."""
    steps = f"steps {cut[0]['n']}–{cut[-1]['n']} not checked"
    more = f"For every step: lockstep scan {target} --save, then lockstep verify {name} (or check --time-limit 1800)."
    if planned is not None and planned >= limit:
        return (f"scanning and planning took {planned / 60:.1f} min, past the {limit / 60:.0f} min limit (it stops new "
                f"installs, not planning), so no step was installed: {steps}. {more}")
    return f"stopped at the {limit / 60:.0f} min limit: {steps}. {more}"


UNCHECKED_SHOWN = 3  # names per list on the Not checked: line, then a count (pypi/warehouse's ran to six lines)


def _first(names: list[str], total: int) -> str:
    rest = total - len(names[:UNCHECKED_SHOWN])
    return ", ".join(names[:UNCHECKED_SHOWN]) + (f" and {rest} more" if rest > 0 else "")


def _unchecked(sc: dict) -> str:
    """What a scan found that the graph doesn't cover, so no plan checks it: versions outside the graph (a Python
    newer or older than it), packages and images not in the catalog, an OS it couldn't name. Each list gives its
    first few names and a count."""
    outside = [f"{p} {c['cycle']}" for p, c in sorted(sc.get("outside_graph", {}).items())]
    parts = [f"{x} (outside the versions the graph covers)" for x in outside] if len(outside) <= UNCHECKED_SHOWN \
        else [f"{_first(outside, len(outside))} (outside the versions the graph covers)"]
    for n in sc.get("notes") or []:
        m = re.match(r"(\d+) (packages not in the catalog|images outside the catalog), not checked: (.*)", n)
        if m:
            what = m[2].replace("packages", "package").replace("images", "image") if m[1] == "1" else m[2]
            names = [x.strip() for x in re.sub(r"(,\s*)?(…|\.\.\.)\s*$", "", m[3]).split(", ") if x.strip()]
            parts.append(f"{m[1]} {what} ({_first(names, int(m[1]))})")
        elif n.startswith("no Ubuntu or Debian release found"):
            parts.append("the OS (no Ubuntu or Debian release named)")
    return "; ".join(parts)


def not_read_line(nr: dict) -> str:
    """check's "Not read:" line: what optional requirement files and extras add, which plans and verify leave out."""
    names, parts = nr["names"], []
    code = nr.get("requires_in_code") or []
    if code:  # setup.py's install_requires, built in code: what it adds isn't known
        parts.append(f"{' and '.join(code)} build{'s' if len(code) == 1 else ''} install_requires in code, which the scan "
                     "doesn't run")
    if nr["sources"]:
        parts.append(" and ".join(nr["sources"]) + " add "
                     + (f"{len(names)} package{'s' if len(names) != 1 else ''} that plans and verify leave out ("
                        + ", ".join(names[:8]) + (", …; lockstep scan lists them all" if len(names) > 8 else "") + ")"
                        if names else "packages that plans and verify leave out")
                     + (f" ({', '.join(nr['in_code'])} builds its extras in code)" if nr.get("in_code") else ""))
    elif code:
        parts[-1] += ", so plans and verify leave out what it adds"
    return "; ".join(parts) + ". If the app runs with them, add them to requirements.txt and check again."


def cmd_check(args) -> None:
    """Scan, plan and verify a repo on a throwaway copy of the store, so the committed store stays as it is."""
    import shutil
    import tempfile
    from .verify import verify

    beat = _Heartbeat("check")

    def progress(text: str) -> None:
        beat.set(text)
        if sys.stderr.isatty():
            sys.stderr.write(f"\r\033[K  {text}…")
            sys.stderr.flush()
    import time
    started = time.monotonic()
    work = Path(tempfile.mkdtemp(prefix="lockstep-check-"))
    store = work / "store"
    try:
        progress("copying the store (yours stays as it is)")
        shutil.copytree(args.store, store)
        progress(f"scanning {args.target}")
        sc = api.scan(args.target, save=True, store=store, components=_sets(args.set),
                      exclude=[x.strip() for x in (args.exclude or "").split(",") if x.strip()])
        if not sc["saved"]:
            print(red(f"{args.target}: nothing the graph covers was found") + "".join(f"\n  note: {n}" for n in sc["notes"]))
            raise SystemExit(2)
        name = sc["name"]
        def show(pl: dict) -> None:
            steps = pl["steps"]
            print(bold(f"Check {args.target}") + dim(f"  goal: {pl['goal']}"))
            for s in steps:
                tags = [t.split(":")[0] for t in _tags(s)]
                print(f"  {s['n']:>3}. {s['summary']}{_raises(s)}" + (red("  " + "  ".join(tags)) if tags else ""))  # whole, never cut
            flags = {}
            for s in steps:
                for t in [t.split(" (")[0].split(":")[0] for t in _tags(s)] + (["to replace or remove"] if s["action"] == "remove" else []):
                    flags[t] = flags.get(t, 0) + 1
            print()
            print(f"  {bold('Scan:')}    {_scan_line(sc)}")
            if sc.get("not_read"):  # optional requirement files and extras: what they add isn't planned or verified
                _wrapped("Not read:", not_read_line(sc["not_read"]))
            if pl["problems"]:
                print(f"  {bold('Plan:')}    " + red("no complete plan: ") + _names_cut(pl["problems"][0], 200))
            elif not steps:
                # nothing to move (DogukanUrker/FlaskBlog at HEAD, Python 3.14): what the plan checked, and what it didn't
                n = len(pl.get("start") or {})
                _wrapped("Plan:", f"0 deploys: none of the {n} component{'s' if n != 1 else ''} it plans for is past end of "
                         f"life on {pl['until']} or deprecated, so {'they meet' if n != 1 else 'it meets'} the goal as "
                         f"{'they are' if n != 1 else 'it is'}")
                if _unchecked(sc):
                    _wrapped("Not checked:", _unchecked(sc))
            else:
                print(f"  {bold('Plan:')}    {len(steps)} deploy{'s' if len(steps) != 1 else ''}"
                      + (" (" + ", ".join(f"{n} {t}" for t, n in flags.items()) + ")" if flags else "")
                      + (f"; not planned: {', '.join(f'''{x['title']} {x['cycle']} → {x['newest']}''' for x in pl['behind'])}"
                         if pl.get("behind") else ""))
            left = _python_left(pl)
            if left:  # the whole Python side stays as it is: said plainly, first (OpenOversight's Python 3.5)
                _wrapped("Python:", f"{left[0]} is older than the graph covers ({left[1]}) and no release in it fits the "
                         f"rest of the stack, so the plan leaves Python at {left[0]} and checks none of the Python "
                         "packages; move it by hand first, then check again (or --set python=<version>)")
            newer = [n.split(" is newer than the graph covers")[0] for n in pl["notes"] if " is newer than the graph covers (" in n]
            if newer:  # left as they are (above): how old the graph is, and the refresh, which nothing requires
                when = api.data_date(store)
                _wrapped("Graph:", f"{', '.join(newer)} {'is' if len(newer) == 1 else 'are'} newer than the graph"
                         + (f", whose newest release is from {when}" if when else "") + ": left as "
                         + ("it is" if len(newer) == 1 else "they are") + ", and the steps that move "
                         + ("its" if len(newer) == 1 else "their") + " partners are flagged UNVERIFIED. Optional, to "
                         "check them too: lockstep fetch && lockstep build")
            cut = next((n for n in pl["notes"] if re.match(r"The \d+ s search|Planned the spine|Planning stopped|Set aside|"
                                                         r"No order that keeps", n)), None)
            if cut:
                first = cut.split(". ")[0].rstrip(".").replace("each with a note below", "each with a note in lockstep plan -v")
                _wrapped("Note:", first + ".")
            again = next((n for n in pl["notes"] if n.startswith("Planned again before installing: ")), None)
            if again:  # verify's re-plan before installing: recorded in check's copy of the store, not yours
                _wrapped("Replanned:", again.split(". That is now in the graph")[0].removeprefix("Planned again before installing: ")
                         + f". This plan is made with that fact, recorded in check's copy of the graph (lockstep verify "
                         f"{name} records it in yours).")
            if pl.get("fell_back"):
                _wrapped("Budget:", _budget_line(args.target, pl, planning[0] if planning else None, args.time_limit))

        progress("planning")
        shown: list = []
        planned_at: list = []  # seconds from the start to the first plan: the time limit doesn't cut planning short
        planning: list = []  # this machine's seconds to plan, for the Budget: line's estimate
        plan_from = time.monotonic()

        def on_plan(res: dict) -> None:  # the plan first, before minutes of installs (and if verify fails, still there)
            if not planned_at:
                planned_at.append(time.monotonic() - started)
                planning.append(time.monotonic() - plan_from)
            if sys.stderr.isatty():
                sys.stderr.write("\r\033[K")
            if not args.json:
                show(res)
                if not args.no_verify and res["steps"]:
                    print(dim("  installing and importing each step (lockstep verify)…"), flush=True)
            shown.append(res)
        ver = None
        # a plan that falls back (its 30 s search ran out) is searched for again once for 180 s, when the time limit
        # leaves room for that and the installs; with --budget, the budget given is the one used
        left = args.time_limit - (time.monotonic() - started)
        retry = None if args.budget else RETRY_BUDGET if left > 2.5 * RETRY_BUDGET else None
        if args.no_verify:
            pl = api.plan(name, _date(args.until), store=store, budget=args.budget, progress=progress, retry=retry)
            on_plan(pl)
        else:  # verify plans (again after each fix it finds): its last plan is the one that was checked
            left = max(60.0, args.time_limit - (time.monotonic() - started))
            try:
                ver = verify(name, _date(args.until), store, progress=progress, budget_plan=args.budget, budget=left,
                             on_plan=on_plan, retry_plan=retry, settings=args.settings, env=_env_args(args.env),
                             flask_app=args.app)
            except Exception as exc:  # report it, and still show the plan
                ver = {"error": f"verify error: {type(exc).__name__}: {exc}"[:300]}
            pl = ver.get("plan") or api.plan(name, _date(args.until), store=store, budget=args.budget, progress=progress)
            if not shown:
                on_plan(pl)
        if sys.stderr.isatty():
            sys.stderr.write("\r\033[K")
        if args.json:
            rows = [r for r in (ver or {}).get("rounds", [{}])[-1].get("rows", []) if r["n"] != 0] if (ver or {}).get("rounds") else []
            return _print_json({"scan": sc, "plan": pl, "verify": ver,
                                "verdicts": {str(n): v for n, v in step_verdicts(pl["steps"], rows).items()} if rows else None})
        first = shown[0] if shown and isinstance(shown[0], dict) else None
        key = lambda s: (s["summary"], tuple(s.get("edits") or []))
        if first is not None and [key(s) for s in first["steps"]] != [key(s) for s in pl["steps"]]:
            # verify's fixes changed the plan: this is the one that was checked
            before = {key(s) for s in first["steps"]}
            rounds = len(ver.get("rounds") or []) if ver else 0
            print("\n" + bold(f"The plan after verify's fixes (round {rounds})") + dim("  (steps marked * changed)"))
            for s in pl["steps"]:
                tags = [t.split(":")[0] for t in _tags(s)]
                mark = " " if key(s) in before else "*"
                print(f" {mark}{s['n']:>3}. {s['summary']}{_raises(s)}" + (red("  " + "  ".join(tags)) if tags else ""))
                if mark == "*":
                    print(f"        {green('do:')} {_do_line(s)}")
            print()
        fix = None
        if ver and ver.get("rounds"):
            rows = [r for r in ver["rounds"][-1]["rows"] if r["n"] != 0]
            bad = [r for r in rows if r["status"] in ("fails", "install-failed") and not r.get("preexisting_only")]
            already = ver["rounds"][-1].get("already_fails") or []
            today = False
            if rows and all(r["status"] == "unchecked" and ("no Python packages" in (r.get("detail") or "")
                                                             or "no Python version" in (r.get("detail") or "")) for r in rows):
                # which of the two: no Python packages, or Python packages and no Python to install them on (OpenOversight
                # read "the scan found no Python packages" with 16 pins listed)
                left = _python_left(pl)
                if any("no Python version" in (r.get("detail") or "") for r in rows):
                    print(f"  {bold('Verify:')}  not run: " + (f"the plan leaves Python at {left[0]}, older than the "
                          "graph covers (above)" if left else "the stack has no Python version (--set python=<version>)"))
                else:
                    print(f"  {bold('Verify:')}  not run: the scan found no Python packages to install, and verify "
                          "doesn't install or check npm packages")
                rows = []
            arm = sorted({m.group(1) for r in rows for m in [re.search(r"can't provide Python ([\d.]+)", r.get("detail") or "")] if m})
            if rows and arm:  # first: uv downloads no Python 3.6 or 3.7 for any platform (0.13: 3.8 and later)
                one = len(arm) == 1
                _wrapped("Python:", f"steps on Python {', '.join(arm)} can't be checked here: uv has no download of "
                         f"{'it' if one else 'them'} for any platform, and none is installed")
            if rows and (ver.get("app") or {}).get("instead_of"):
                _wrapped("Settings:", f"your app was started with {ver['app']['settings']}: {_instead_of(ver['app'])}")
            elif rows and (ver.get("app") or {}).get("from") == "the project's settings modules":
                # a guess (OpenSlides names its settings at run time): say so, and how to name another
                _wrapped("Settings:", f"your app was started with {ver['app']['settings']}, which verify picked: "
                         "manage.py and the deploy files name none; to start it with another, check again with "
                         "--settings <module>")
            a = ver.get("app") or {}
            if rows and (a.get("env_file") or a.get("env_given")):
                given = f"{', '.join(a['env_given'])} from --env" if a.get("env_given") else ""
                _wrapped("Env:", (f"your app was started with the example values in your {a['env_file']}, with "
                                  "production mode, a test secret and a scratch SQLite database set over them"
                                  + (f", and {given}" if given else "")) if a.get("env_file") else
                         f"your app was started with {given}, over production mode, a test secret and a scratch "
                         "SQLite database")
            if rows:
                _wrapped("Verify:", _plain(_verify_summary(rows, ver.get("app"), ver.get("here")))
                         + (" (the stack as it is fails the same way today)" if today else "")
                         + f" ({ver['seconds']:.0f} s, {ver['platform']})")
            if ver.get("caps"):
                used = set(ver["rounds"][-1].get("caps_used") or []) >= set(ver["caps"])
                _wrapped("Caps:", "add " + ", ".join(ver["caps"]) + " to your requirements first: dependencies they don't "
                         "pin moved on and break the stack as it is; "
                         + ("the steps above were checked with them" if used else
                            f"verify found them in its last round (round {len(ver['rounds'])}), so not "
                            f"every step was checked with them yet: after the scan under Next, lockstep verify {name} "
                            f"--rounds {len(ver['rounds']) + 1}"))
            if already:
                _wrapped("Today:", _today_text(already))
            if rows:
                verdict = step_verdicts(pl["steps"], rows)
                safe = [n for n, v in verdict.items() if v == "safe"]
                unsure = [n for n, v in verdict.items() if v == "unverified"]
                # LOCKSTEP is a label, not a badge (README): say so where a step this line names carries it
                locked = {s["n"] for s in pl["steps"] if s.get("lockstep")}
                label = lambda ns: " (LOCKSTEP is a label, not a badge: its packages move in one deploy)" \
                    if locked & set(ns) else ""
                _wrapped("Safe:", (_steps_text(safe) + f" (no badge; verify installed {'it' if len(safe) == 1 else 'each'}, "
                                   "imported every package and started your app there" + _safe_with(ver) + ": "
                                   + _started_what(rows, safe) + ")" + label(safe)) if safe else "no step: a step is "
                         "safe only with no badge where verify installed it, imported every package and started your app")
                if unsure:
                    one = len(unsure) == 1
                    needs = _env_hint([r for r in rows if r["n"] in unsure])
                    _wrapped("Unverified:", f"{_steps_text(unsure)}: no badge{label(unsure)}, but verify didn't start your app there "
                             f"({needs or 'reasons above'}), so not safe until you test {'it' if one else 'them'} as you "
                             "would a flagged step")
                failing = [n for n, v in verdict.items() if v == "fails" and not ({t.split(" (")[0].split(":")[0]
                           for t in _tags(next(s for s in pl["steps"] if s["n"] == n))} & set(HEDGES))]
                if failing:
                    origin = _carried_from(pl["steps"], rows)
                    carried = {n: origin[n] for n in failing if n in origin}
                    by_origin: dict = {}
                    for n, o in carried.items():
                        by_origin.setdefault(o, []).append(n)
                    new = [n for n in failing if n not in carried]
                    parts = [f"{_steps_text(ns)} {'fails' if len(ns) == 1 else 'fail'} as step {o} does"
                             for o, ns in sorted(by_origin.items())]
                    if parts:
                        _wrapped("Carried over:", "; ".join(parts) + ": no badge, but the failure first appears at "
                                 "that earlier step, so fix it there")
                    if new:
                        first_row = next(r for r in rows if r["n"] == new[0])
                        f0 = next((x for x in first_row.get("failures") or [] if not x.get("preexisting")),
                                  (first_row.get("failures") or [{}])[0])
                        early = _unchecked_before(new[0], rows, pl["steps"], f0)
                        _wrapped("Fails:", f"{_steps_text(new)}: no badge, but verify found {'it' if len(new) == 1 else 'them'} "
                                 "failing" + (f" ({_earlier_text(new[0], early)})" if early else
                                              " for a cause the step brings (reasons above)")
                                 + ": test it as you would a flagged step")
            if bad:
                f = next((x for x in bad[0].get("failures") or [] if not x.get("preexisting")),
                         (bad[0].get("failures") or [{}])[0])
                what = f"{f.get('module')}: {f.get('error', '').split(' (/')[0]}" if f else bad[0].get("detail", "")
                early = _unchecked_before(bad[0]["n"], rows, pl["steps"], f or {})
                fix = (f"{_earlier_text(bad[0]['n'], early)}. At step {bad[0]['n']}: " if early else f"step {bad[0]['n']}: ") \
                    + what + (f" → {f['hint']}" if f.get("hint") else "")
        elif ver and ver.get("error"):
            print(f"  {bold('Verify:')}  not run: {ver['error']}")
        elif ver and ver.get("not_run"):
            print(f"  {bold('Verify:')}  not run: {ver['not_run']}")
        needs = _env_hint(ver["rounds"][-1]["rows"]) if ver and ver.get("rounds") else None
        if needs:  # the app's start, at every step, wants a variable check can't invent
            fix = f"{fix}; and {needs}" if fix else needs
        if fix:
            _wrapped("Fix:", fix)
        if ver and ver.get("rounds"):
            cut_rows = [r for r in ver["rounds"][-1]["rows"] if "budget ran out" in (r.get("detail") or "")]
            if cut_rows:
                _wrapped("Limit:", _limit_line(cut_rows, args.time_limit, planned_at[0] if planned_at else None,
                                               args.target, name))
        py = "python" in sc["components"]
        if not pl["steps"] and not pl["problems"]:  # no step to explain or verify
            _wrapped("Next:", f"lockstep scan {args.target} --save, then lockstep status {name} for each component's end "
                     f"of life, or lockstep plan {name} --until <a later date> to look further ahead.")
        else:
            _wrapped("Next:", f"lockstep scan {args.target} --save, then lockstep plan {name} -v for every step's reasons"
                     + ("" if args.no_verify or not py else f" and lockstep verify {name} for each step's imports") + ".")
    finally:
        beat.stop()
        shutil.rmtree(work, ignore_errors=True)


def cmd_verify(args) -> None:
    from .verify import verify
    beat = _Heartbeat("verify")

    def progress(text: str) -> None:
        beat.set(text)
        if sys.stderr.isatty():
            sys.stderr.write(f"\r\033[K  {text}…")
            sys.stderr.flush()
    try:
        res = verify(args.stack, _date(args.until), args.store, rounds=args.rounds, budget=args.budget,
                     progress=progress, settings=args.settings, env=_env_args(args.env), flask_app=args.app)
    finally:
        beat.stop()
    if sys.stderr.isatty():
        sys.stderr.write("\r\033[K")
    if args.json:
        return _print_json(res)
    if res.get("error"):
        print(red(res["error"]))
        raise SystemExit(2)
    print(bold(f"Verify {res['stack']}") + dim(f"  each step installed in a throwaway venv (uv) and its packages imported, "
                                              f"on {res['platform']}"))
    app = res.get("app") or {}
    if app.get("candidates"):
        print(dim(f"  and your Flask app started at each step: {', '.join(c[0] + (':' + c[1] if c[1] else '') for c in app['candidates'])} "
                  "(its code runs, with SECRET_KEY and a scratch SQLite DATABASE_URL)"))
    elif app.get("settings"):
        print(dim(f"  and your Django project set up at each step: {app['settings']}"
                  + (f" ({_instead_of(app)})" if app.get("instead_of") else
                     f" (named in {app['from']})" if app.get("from") else "")
                  + ", then its urls, Django's system checks (manage.py check) and its apps' template tags (its code "
                  "runs, with SECRET_KEY and a scratch SQLite DATABASE_URL)"))
    elif app.get("skip"):
        print(yellow(f"  your app not started: {app['skip']}"))
    for rnd in res["rounds"]:
        if len(res["rounds"]) > 1:
            print(cyan(f"\n  round {rnd['round']}: a {rnd['plan_steps']}-step plan"))
        for r in rnd["rows"]:
            head = f"  {'now' if r['n'] == 0 else str(r['n']) + '.':>4} {r['summary']}" + (
                dim(f"  (same Python install as step {r['same_as']})") if r.get("same_as") is not None else "")
            st = r["status"]
            if st == "ok":
                part = len(r.get("inconclusive") or []) + len(r.get("skipped") or [])
                print(f"{head}  " + (yellow(f"imports: {r['imported']} modules, {part} not checked") if part else
                                     green(f"imports: {r['imported']} modules")) + dim(f"  ({r.get('seconds', 0):.0f} s)"))
            elif st == "fails":
                print(f"{head}  " + (red("ALREADY FAILS, before any step") if r["n"] == 0 else
                                     yellow("FAILS AS THE CURRENT STACK DOES (not caused by this plan)")
                                     if r.get("preexisting_only") else red("FAILS TO IMPORT")))
                for f in r["failures"]:
                    if f.get("preexisting") and not args.verbose:
                        continue  # shown at step 0
                    where = f", in {f['package']}'s code" if f.get("imported") and f["package"] != f["imported"] else ""
                    print(f"        {red('import')} {f['module']} ({f.get('imported') or f['package']} {f.get('version', '')}{where}): "
                          f"{f['error'].split(' (/')[0]}")
                    if f.get("unplannable"):
                        print(f"        {yellow('why the plan can’t route around it:')} {f['unplannable']}")
                    for fact in f.get("facts", []):
                        print(f"        {yellow('recorded in the graph:')} {fact} (the plan is made again around it)")
                    if f.get("hint"):
                        print(f"        {yellow('hint:')} {f['hint']}")
            elif st == "install-failed":
                print(f"{head}  " + (yellow("DOESN'T INSTALL ON THIS MACHINE: verify could not run the stack as it is here")
                                     if r["n"] == 0 else
                                     yellow("DOESN'T INSTALL HERE, AS THE STACK AS IT IS (not caused by this plan)")
                                     if r.get("preexisting_only") else red("DOESN'T INSTALL")) + f"  {r['detail'][:300]}")
                if r.get("hint"):
                    print(f"        {yellow('hint:')} {r['hint']}")
                for fact in r.get("facts", []):
                    print(f"        {yellow('recorded in the graph:')} {fact} (the plan is made again around it)")
            else:
                print(f"{head}  " + dim(f"not checked: {r['detail']}"))
            if r.get("build_constraint") and not r.get("same_as"):
                print(dim(f"        built with {r['build_constraint']} as a build constraint: an old sdist's setup.py uses "
                          "what today's setuptools removed (PIP_CONSTRAINT or UV_BUILD_CONSTRAINT)"))
            if r.get("capped") and r["n"] == 0:
                print(f"        {yellow('capped:')} {', '.join(r['capped'])}: dependencies your requirements don't pin moved on; "
                      "with these caps the stack as it is imports, and the next round plans them in")
            if r.get("app_started") and not r.get("same_as"):
                a = r["app_started"]
                print(dim(f"        your app: {a['module']} " + ("set up, its urls imported" if a.get("kind") == "django" else "started")
                          + f", {a['routes']} {'URL patterns' if a.get('kind') == 'django' else 'routes'}"
                          + (f"; manage.py check passed, {a.get('template_tags', 0)} template tag modules imported"
                             if a.get("complete") else "")
                          + (f", {a['migrations']} migrations and {a['modules']} modules of its own apps imported"
                             if a.get("complete") and "migrations" in a else "")
                          + (f"; not imported: {'; '.join(a['not_imported'])}" if a.get("not_imported") else "")
                          + (f"; {a['modules']} modules of its package imported" if a.get("kind") != "django"
                             and "modules" in a and not a.get("modules_failed") else "")
                          + (f"; {a['db']} passed" if a.get("db") else "; db.create_all() failed (above)" if a.get("db_failed") else "")))
            if r.get("dev_installed") and not r.get("same_as"):
                print(dim(f"        installed for your app's start: {', '.join(r['dev_installed'])} (set aside as "
                          "development-only, but your app imports it when it starts)"))
            if r.get("substituted") and not r.get("same_as"):
                print(dim(f"        installed in its place: {'; '.join(r['substituted'])}"))
            if r.get("skipped") and st in ("ok", "fails", "install-failed"):
                print(dim(f"        left out, can't be built here (the rest was installed and imported): {'; '.join(r['skipped'])}"))
            for x in r.get("inconclusive", [])[:3]:
                print(dim(f"        not checked (needs a configured app): {x}"))
    rows = [r for r in res["rounds"][-1]["rows"] if r["n"] != 0]
    if res.get("caps"):
        print("\n  " + yellow("Add to your requirements first: " + ", ".join(res["caps"]))
              + " (dependencies they don't pin moved on and break the stack as it is; every step above keeps them)")
    today = res["rounds"][-1].get("already_fails") or []
    if today:
        print("\n  " + yellow(TODAY_HEAD[0].upper() + TODAY_HEAD[1:] + ":"))
        for t in today:
            print(f"    - {t}")
        if not any("likely this machine" in t for t in today):
            print("  " + dim(TODAY_WHERE[0].upper() + TODAY_WHERE[1:] + "."))
    print("\n  " + _verify_summary(rows, res.get("app"), res.get("here")) + dim(f"  ({res['seconds']:.0f} s)"))


def _python_left(pl: dict) -> tuple[str, str] | None:
    """(version, what the graph covers) when the plan leaves the stack's Python as it is: older than the graph, and
    no release in it fits the rest of the stack."""
    for n in pl.get("notes") or []:
        m = re.match(r"Python ([\d.]+) is older than the graph covers \(([^)]+)\), and no Python release", n)
        if m:
            return m.group(1), m.group(2)
    return None


def _scan_line(sc: dict) -> str:
    """check's Scan: line: the components found, and the Python and Node.js versions, saying when Python was assumed
    (OpenSlides/OpenSlides@3.1 read "Python 3.8" as if the repo named it; the scan's note said it was assumed)."""
    older = len(sc["outside_graph"])
    assumed = {"python": " (assumed: the repo names none; --set python=<version>)"} if any(
        n.startswith("no Python version found") and "assumed Python" in n for n in sc["notes"]) else {}
    return (f"{len(sc['components']) + older} components in the graph"
            + (f" ({older} on release{'s' if older != 1 else ''} it doesn't have)" if older else "")
            + "".join(f", {t} {(sc['components'].get(p) or sc['outside_graph'][p])['cycle']}{assumed.get(p, '')}"
                      for p, t in (("python", "Python"), ("nodejs", "Node.js"))
                      if p in sc["components"] or p in sc["outside_graph"])
            + ("" if "python" in sc["components"] or "python" in sc["outside_graph"]
               or not any(n.startswith("no Python version found") for n in sc["notes"])
               else "; no Python version found and none could be assumed, so no Python step is planned (--set "
                    "python=<version>)")
            + ("" if "nodejs" in sc["components"] or not any(n.startswith("no Node.js version") for n in sc["notes"])
               else "; no Node.js version found (--set nodejs=<version>)"))


def _raises(s: dict) -> str:
    """The pins a step raises beyond its own moves, for check's step list, which shows no do: line: a package set aside
    or outside the graph raised for what the step brings (briancappello/flask-react-spa: step 2 moves alembic to 1.14,
    which needs SQLAlchemy 1.3, and raises the set-aside SQLAlchemy 1.2.19 to 1.3.0; the step list said neither, and
    read as a step uv can't install). A patch raise within a package's own release line (by its own node) isn't named."""
    from .catalog import product_index
    index = product_index()
    out = [f"{index.get(b['package'], {}).get('title', b['package'])} {b['from']} → {str(b['to']).lstrip('=@')}"
           for b in s.get("bumps") or [] if b.get("from") and b.get("to")
           and not str(b.get("by") or "").startswith(b["package"] + "-")]
    return ("; raises " + ", ".join(out)) if out else ""


def _started_what(rows: list[dict], safe: list[int]) -> str:
    """What "started your app" ran at the safe steps, and what it didn't: vitorfs/parsifal's steps 11-12 read "Safe"
    where manage.py check passed but `migrate` crashes (a migration imports django.utils.timezone.utc, gone in Django
    5.0). Migrations and modules are named only where the run imported them (an older saved run didn't)."""
    apps = [r.get("app_started") or {} for r in rows if r["n"] in safe]
    if any(a.get("kind") == "django" for a in apps):
        return ("its settings, urls and template tags loaded and manage.py check passed"
                + ("; every migration and every module of its own apps imported" if all("migrations" in a for a in apps)
                   else "")
                + (", except those that need an app not in INSTALLED_APPS (Django doesn't load them either)"
                   if any(a.get("not_imported") for a in apps) else "")
                + "; no database migrated, no page rendered")
    return ("app created" + (", every module of its package imported" if all("modules" in a for a in apps) else "")
            + (", its tables created on SQLite" if any(a.get("db") for a in apps) else "") + "; no page rendered")


def _safe_with(ver: dict) -> str:
    """What a safe claim was checked with beyond the step's own pins: the caps verify added (on the first step's do:
    line) and the variables of the project's example env file, so the claim names its conditions."""
    caps = ver.get("caps") or []
    used = [c for c in (ver.get("rounds") or [{}])[-1].get("caps_used") or [] if c in caps]
    # the caps the last round found are on the do: line but weren't installed yet (testdrivenio/flask-on-docker: step
    # 6 safe with jinja2<3.1 and itsdangerous<2.1, werkzeug<2.0 found then; the Safe: line named none of them)
    rest = [c for c in caps if c not in used]
    env = (ver.get("app") or {}).get("env_file")
    said = ([f"with {', '.join(used)} added (step 1's do: line" + (f"; not yet with {', '.join(rest)}, found in the "
                                                                    "last round" if rest else "") + ")"] if used else []) \
        + ([f"with the variables of your {env}"] if env else [])
    return (", " + " and ".join(said)) if said else ""


def _instead_of(app: dict) -> str:
    """Why verify started the app with another settings module than the one the project names."""
    was = app["instead_of"]
    return (f"{was['settings']}, {'named in ' + app['from'] if app.get('from') else 'which manage.py names'}, imports "
            f"{', '.join(was['absent'])}, which the requirements verify installed don't provide (a development "
            "requirements file's, perhaps)")


def _steps_text(ns: list[int]) -> str:
    """[1, 2, 3, 5] -> "steps 1–3, 5"."""
    runs, ns = [], sorted(ns)
    for n in ns:
        if runs and n == runs[-1][1] + 1:
            runs[-1][1] = n
        else:
            runs.append([n, n])
    return ("steps " if len(ns) > 1 else "step ") + ", ".join(f"{a}–{b}" if b > a else str(a) for a, b in runs)


def _unchecked_before(n: int, rows: list[dict], steps: list[dict], failure: dict) -> dict | None:
    """The steps verify couldn't check just before step n, the first failing step it checked, and those of them that
    moved a package the failure names (its package, importer or provider, or a module in its traceback): the break
    may start there. PokeAPI/pokeapi@5c6aac1: step 3 moved Django REST framework 3.9 -> 3.13, and Fix: blamed step 9,
    the first step checked (no Python 3.7 here), for drf-ujson's import of rest_framework.compat.six."""
    status = {r["n"]: r["status"] for r in rows}
    gap = []
    for k in sorted((k for k in status if 0 < k < n), reverse=True):
        if status[k] != "unchecked":
            break
        gap.insert(0, k)
    if not gap:
        return None
    norm = lambda x: re.sub(r"[-_.]+", "_", (x or "").lower())
    names = {norm(failure.get(k)) for k in ("package", "imported", "provider") if failure.get(k) and failure.get(k) != "your app"}
    said = (failure.get("error") or "") + "\n" + (failure.get("traceback") or "")
    names |= {norm(m) for m in re.findall(r"site-packages/([A-Za-z_]\w*)/", said) + re.findall(r"from '([A-Za-z_]\w*)", said)}
    from .catalog import product_index
    index = product_index()
    moved = []
    for s in steps:
        if s["n"] not in gap:
            continue
        for m in s.get("moves") or []:
            prod = (m.get("to") or "").rsplit("-", 1)[0]
            if norm(prod) in names:
                a, b = (m.get("from") or "").rsplit("-", 1)[-1], (m.get("to") or "").rsplit("-", 1)[-1]
                moved.append(f"step {s['n']} moved {index.get(prod, {}).get('title', prod)} {a} → {b}")
    return {"first": not any(status[k] != "unchecked" for k in status if 0 < k < n), "gap": gap, "moved": moved}


def _earlier_text(n: int, e: dict) -> str:
    """_unchecked_before's finding, in words, for the Fix: and Fails: lines."""
    gap, many = _steps_text(e["gap"]), len(e["gap"]) > 1
    head = (f"step {n} is the first step checked here ({gap} {'weren' if many else 'wasn'}'t)" if e["first"]
            else f"{gap} before step {n} {'weren' if many else 'wasn'}'t checked")
    if e["moved"]:
        return head + f"; {'; '.join(e['moved'])}, which this failure names, so the break may start there"
    return head + f"; {'none of them moved a package' if many else 'it moved no package'} this failure names, though " \
                  "the break may still start earlier"


def _names_cut(text: str, n: int) -> str:
    """text in at most n characters, its longest list of names shortened at a name, with "+N more": check's Plan: line
    read "… celery, dj-database-url, django, django-allauth, django-extensions, django-f" (pythonindia/junction)."""
    if len(text) <= n:
        return text
    name = r"[\w@/-]+(?:\.[\w@/-]+)*"  # a dot inside a name (zope.interface), not the sentence's full stop
    lists = list(re.finditer(rf"(?:{name}, )+{name}", text))
    if not lists:
        return _clip(text, n)
    m = max(lists, key=lambda x: len(x.group(0)))
    names = m.group(0).split(", ")
    for k in range(len(names) - 1, 0, -1):
        short = ", ".join(names[:k]) + f" +{len(names) - k} more"
        if len(text[:m.start()] + short + text[m.end():]) <= n:
            return text[:m.start()] + short + text[m.end():]
    for k in range(len(names) - 1, 0, -1):  # the rest of the text doesn't fit either: up to the list's end
        short = ", ".join(names[:k]) + f" +{len(names) - k} more…"
        if len(text[:m.start()] + short) <= n:
            return text[:m.start()] + short
    return _clip(text, n)


def _clip(text: str, n: int) -> str:
    """text, shortened to at most n characters at a word boundary, with "…" where it was shortened."""
    if len(text) <= n:
        return text
    cut = text[:n - 1]
    cut = cut[:cut.rfind(" ")] if " " in cut else cut
    return cut.rstrip(" ,;:/(") + "…"


def _env_args(items: list[str] | None) -> dict:
    """--env KEY=VAL, repeated, as a dict; a KEY without a value is an error (a value is never guessed)."""
    out = {}
    for x in items or []:
        key, sep, val = x.partition("=")
        if not sep or not re.fullmatch(r"[A-Za-z_]\w*", key):
            raise SystemExit(f"lockstep: --env wants KEY=VALUE (got {x!r})")
        out[key] = val
    return out


def _env_hint(rows: list[dict]) -> str | None:
    """The variables verify found the app's start failing without, once each, in the words to give them: "the app
    needs DOMAIN set: re-run with --env DOMAIN=…"."""
    names = []
    for r in rows:
        for x in r.get("inconclusive") or []:
            for v in re.findall(r"the app needs (\w+) set: re-run with --env", x):
                if v not in names:
                    names.append(v)
    if not names:
        return None
    return f"the app needs {' and '.join(names)} set: re-run with " + " ".join(f"--env {v}=…" for v in names)


def _app_ran(r: dict) -> bool:
    """The app started at this step, and its own check didn't fail there: SamR1/FitTrackee read "your app started at 8
    of 15 steps" beside "8 fail", the 8 where create_app() ran and db.create_all() then failed."""
    a = r.get("app_started") or {}
    return bool(a) and not a.get("db_failed") and not any(
        str(f.get("module", "")).startswith("your app") and not f.get("preexisting") for f in r.get("failures") or [])


def _app_reasons(rows: list[dict]) -> str:
    """Why verify didn't start the app, step by step, the same reason given once with its steps: every reason, so no
    step's is hidden (bootcamp's steps 23-27 once read "and 1 more reasons")."""
    by: dict[str, list[int]] = {}
    for r in rows:
        if _app_ran(r):
            continue
        if r["status"] == "unchecked":
            why = r.get("detail") or "not checked"
        elif r["status"] == "install-failed":  # what this machine can't build is left out, so this is the step's
            why = "the step doesn't install" + (f" ({_clip(r['detail'], 140)})" if r.get("detail") else "")
        else:
            mine = [f for f in r.get("failures") or [] if str(f.get("module", "")).startswith("your app")]
            said = [x for x in r.get("inconclusive") or [] if x.startswith("your ")]
            why = (f"{mine[0]['module']}: {mine[0]['error'].split(' (/')[0]}" if mine else said[0] if said
                   else "no app check ran (the step installs none of the app's framework)")
        # one reason across Pythons: 3.10 names the class in a TypeError ("Signal.__init__() got ..."), 3.8 doesn't
        by.setdefault(_clip(re.sub(r"\b[A-Za-z_]\w*\.(__\w+__\(\))", r"\1", why), 200), []).append(r["n"])
    parts = [f"{_steps_text(ns)}: {why}" for why, ns in by.items()]
    return "; ".join(parts)


def _app_summary(rows: list[dict], app: dict | None) -> str | None:
    """Whether verify started the project's own app, for the first words of the summary: a step that installs and
    imports its packages may still break the app, which only starting it shows. With why, where it didn't."""
    if not app:
        return None
    if app.get("skip"):
        return f"your app not started ({app['skip']})"
    started = [r for r in rows if _app_ran(r)]
    if not started:
        return f"your app not started at any step ({_app_reasons(rows)})" if rows else "your app not started"
    if len(started) < len(rows):
        return f"your app started at {len(started)} of {len(rows)} steps (not at {_app_reasons(rows)})"
    return None


def _verify_summary(rows: list[dict], app: dict | None = None, here: str | None = None) -> str:
    """Steps that install and import everything checked; those with parts not checked (modules that need a configured
    app or that the app's start checks instead, packages this machine can't build), counted apart and never as passing; failures; steps not checked at all.
    First, when verify couldn't run the stack as it is on this machine, that (never the stack's failure), then, when it
    didn't start the project's own app at every step, that and why."""
    full = [r for r in rows if r["status"] == "ok" and not r.get("inconclusive") and not r.get("skipped")]
    part = [r for r in rows if r["status"] == "ok" and r not in full]
    today = [r for r in rows if r["status"] in ("fails", "install-failed") and r.get("preexisting_only")]
    bad = [r for r in rows if r["status"] in ("fails", "install-failed") and not r.get("preexisting_only")]
    none = len(rows) - len(full) - len(part) - len(bad) - len(today)
    bits = [(green if not bad else str)(f"{len(full)} of {len(rows)} steps install and import everything checked")]
    if part:
        bits.append(yellow(f"{len(part)} import with parts not checked (modules that need a configured app or that "
                           "your app's start checks instead, or packages this machine can't build)"))
    if bad:
        bits.append(red(f"{len(bad)} fail"))
    if today:
        bits.append(yellow(f"{len(today)} fail only as the stack as it is does here (not caused by this plan)"))
    if none:
        bits.append(dim(f"{none} not checked here"))
    head = _app_summary(rows, app)
    return "; ".join(([yellow(f"verify could not run here: {here}")] if here else [])
                     + ([yellow(head)] if head else []) + bits)


def cmd_steps(args) -> None:
    rows = api.steps(args.stack, args.store)
    if args.json:
        return _print_json(rows)
    if not rows:
        print(f"no saved plan for {args.stack}; run: lockstep plan {args.stack} --save")
        return
    print(bold(rows[0]["plan"]) + dim(f"  goal: {rows[0]['goal']}"))
    for r in rows:
        mark = green("✓ done") if r["status"] == "done" else dim("· todo")
        tags = _tags({**r, "resolver": {"status": r.get("resolver"), "conflict": []}})
        tag = "".join(("  " + (yellow(t) if t == "LOCKSTEP" else red(t.split(":")[0]))) for t in tags)
        print(f"  {r['n']:>2}. {mark}  {r['summary']}{tag}")
        if r["status"] != "done":
            print(f"            {green('do:')} {_do_line({**r, 'resolver': {}})}")


def cmd_done(args) -> None:
    res = api.done(args.stack, args.n, args.store, force=args.force)
    if res.get("already_done"):
        print(dim("already done: ") + res["step"]["summary"])
        return
    print(green("done ") + res["step"]["summary"])
    for m in res["moved"]:
        print(dim(f"  stack now uses {m['new']} instead of {m['old']}"))


def cmd_traps(args) -> None:
    rows = api.traps(args.store)
    if args.json:
        return _print_json(rows)
    print(bold("Lockstep traps") + dim("  (upgrades that force a library to change in the same deploy)"))
    for r in rows:
        print(f"  {r['product']} {r['from']} → {r['to']}: no {r['library']} release supports both")


def cmd_query(args) -> None:
    _print_json(api.cypher(args.cypher, store=args.store, write=args.write))


def cmd_export_web(args) -> None:
    from .export import export_web
    out = export_web(Path(args.store), Path(args.out))
    print(green("wrote ") + str(out))


def cmd_mcp(args) -> None:
    from .mcp_server import serve
    serve(args.store)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="lockstep", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--store", default=os.environ.get("LOCKSTEP_STORE") or str(STORE_DIR),
                    help="Relate store (default: $LOCKSTEP_STORE, else data/store, a markdown-vault directory)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("fetch", help="refresh data/raw from the public sources (network)")
    p.add_argument("--only", nargs="*", help="only these catalog products")
    p.set_defaults(fn=cmd_fetch)

    p = sub.add_parser("build", help="rebuild the store from data/raw and load examples/*.yml")
    p.add_argument("--no-examples", action="store_true")
    p.add_argument("--plans", action="store_true", help="also plan and save a plan for each example stack")
    p.add_argument("--until", help="goal date for --plans (default: one year from today)")
    p.set_defaults(fn=cmd_build)

    p = sub.add_parser("stacks", help="list stacks in the store")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_stacks)

    p = sub.add_parser("add-stack", help="load a stack YAML file into the store")
    p.add_argument("file")
    p.set_defaults(fn=cmd_add_stack)

    p = sub.add_parser("scan", help="read a project (directory or GitHub owner/repo@ref) into a stack")
    p.add_argument("path")
    p.add_argument("--name")
    p.add_argument("--save", action="store_true", help="save the stack into the store")
    p.add_argument("--write", metavar="FILE", help="also write the stack as YAML")
    p.add_argument("--exclude", metavar="NAMES", help="comma-separated packages to leave out (as lockstep.yml's exclude:)")
    p.add_argument("--set", metavar="P=V", help="versions the scan can't find, comma-separated: nodejs=14,python=3.8 "
                                                "(as lockstep.yml's components:)")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_scan)

    p = sub.add_parser("status", help="end-of-life status of a stack")
    p.add_argument("stack")
    p.add_argument("--on", help="date to check (default today)")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_status)

    p = sub.add_parser("prove", help="Relate checks every saved step: each REQUIRES edge met by a COMPATIBLE_WITH edge")
    p.add_argument("stack", help="the stack whose saved plan to prove")
    p.add_argument("-v", "--verbose", action="store_true", help="the evidence behind each step's edges")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_prove)

    p = sub.add_parser("why", help="what blocks a target release")
    p.add_argument("stack")
    p.add_argument("target", help="e.g. django=5.2")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_why)

    p = sub.add_parser("plan", help="the order of upgrades your stack can take")
    p.add_argument("stack")
    p.add_argument("--until", help="nothing may reach end of life before this date (default: one year from today)")
    p.add_argument("--target", action="append", help="also reach this release, e.g. django=5.2 (repeatable)")
    p.add_argument("--save", action="store_true", help="store the plan in the graph")
    p.add_argument("--jump", action="store_true",
                   help="allow skipping release lines that Django's and Wagtail's docs say to go through one at a time")
    p.add_argument("-v", "--verbose", action="store_true", help="show what the packages declare at each step")
    p.add_argument("--budget", type=float, metavar="SECONDS",
                   help="planning work, setting plugins aside included (default 30): up to that many seconds on a 2-core "
                        f"machine, longer on a slower one, where a wall-clock guard stops it at {clock.WALL_FACTOR:g} times "
                        "that; past it, the best plan so far")
    p.add_argument("--no-check", action="store_true",
                   help="skip checking each step against your own pins (PyPI metadata and uv pip compile; needs the network)")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_plan)

    p = sub.add_parser("check", help="your own repo in one command: scan, plan, verify, a short summary (store untouched)")
    p.add_argument("target", help="a local folder, or a GitHub owner/repo[@ref]")
    p.add_argument("--until", help="goal date (default: one year from today)")
    p.add_argument("--no-verify", action="store_true", help="skip installing and importing each step")
    p.add_argument("--budget", type=float, metavar="SECONDS",
                   help="planning work (default 30): up to that many seconds on a 2-core machine, longer on a slower one, "
                        f"where a wall-clock guard stops it at {clock.WALL_FACTOR:g} times that")
    p.add_argument("--exclude", metavar="NAMES", help="comma-separated packages to leave out (as lockstep.yml's exclude:)")
    p.add_argument("--set", metavar="P=V", help="versions the scan can't find, comma-separated: nodejs=14,python=3.8")
    p.add_argument("--time-limit", type=float, default=600, metavar="SECONDS",
                   help="seconds from the start after which no new install starts (default 600); the steps checked by "
                        "then are reported. Planning isn't cut short by it: its budget is work (--budget)")
    p.add_argument("--settings", metavar="MODULE", help="the Django settings module to start your app with (as "
                   "DJANGO_SETTINGS_MODULE), when verify picks the wrong one or finds none")
    p.add_argument("--app", metavar="MODULE:OBJECT", help="the Flask app to start, as module:object or "
                   "path/to/file.py:object from the project's top (searx/webapp.py:app), when verify picks the wrong "
                   "one or finds none")
    p.add_argument("--env", action="append", default=[], metavar="KEY=VAL",
                   help="an environment variable your app needs to start (DOMAIN=example.org), repeatable; given only "
                        "to the app's start, never stored")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_check)

    p = sub.add_parser("verify", help="install and import each step of the plan in a throwaway venv (uv); minutes")
    p.add_argument("stack")
    p.add_argument("--until", help="goal date for the plan (default: one year from today)")
    p.add_argument("--rounds", type=int, default=3, help="re-plan and re-check after recording failures (default 3)")
    p.add_argument("--budget", type=float, default=900, metavar="SECONDS", help="time for all installs (default 900)")
    p.add_argument("-v", "--verbose", action="store_true", help="also repeat, at each step, the failures the current stack already has")
    p.add_argument("--settings", metavar="MODULE", help="the Django settings module to start your app with (as "
                   "DJANGO_SETTINGS_MODULE), when verify picks the wrong one or finds none")
    p.add_argument("--app", metavar="MODULE:OBJECT", help="the Flask app to start, as module:object or "
                   "path/to/file.py:object from the project's top (searx/webapp.py:app), when verify picks the wrong "
                   "one or finds none")
    p.add_argument("--env", action="append", default=[], metavar="KEY=VAL",
                   help="an environment variable your app needs to start (DOMAIN=example.org), repeatable; given only "
                        "to the app's start, never stored")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_verify)

    p = sub.add_parser("steps", help="the saved plan and its progress")
    p.add_argument("stack")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_steps)

    p = sub.add_parser("done", help="mark a step done and move the stack forward")
    p.add_argument("stack")
    p.add_argument("n", type=int)
    p.add_argument("--force", action="store_true", help="mark it even if earlier steps are not done")
    p.set_defaults(fn=cmd_done)

    p = sub.add_parser("traps", help="upgrades anywhere in the graph that force a lockstep deploy")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_traps)

    p = sub.add_parser("query", help="run Cypher against the store (JSON out)")
    p.add_argument("cypher")
    p.add_argument("--write", action="store_true", help="allow writes")
    p.set_defaults(fn=cmd_query)

    p = sub.add_parser("export-web", help="export the graph for the browser explorer")
    p.add_argument("--out", default=str(ROOT / "web" / "graph.json"))
    p.set_defaults(fn=cmd_export_web)

    p = sub.add_parser("mcp", help="run the Lockstep MCP server on stdio")
    p.set_defaults(fn=cmd_mcp)

    # --store also works after the subcommand (lockstep scan ... --store X)
    for name, sp in sub.choices.items():
        if name not in ("fetch", "export-web"):
            sp.add_argument("--store", default=argparse.SUPPRESS, help="Relate store (same as before the subcommand)")
    args = ap.parse_args(argv)
    from relate.exceptions import Error as RelateError
    try:
        args.fn(args)
    except (LookupError, ValueError) as exc:
        print(red(f"lockstep: {exc}"), file=sys.stderr)
        sys.exit(2)
    except RelateError as exc:  # a Cypher error from Relate: one line, not a traceback
        print(red(f"lockstep: Relate: {exc}"), file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
