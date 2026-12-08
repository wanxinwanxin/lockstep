"""The Dec 7 crash sweep's results file (proof/crash-sweep/results.json), from the runner's raw results and logs and the
memory sampler's log. stdlib and lockstep only.

  .venv/bin/python scripts/crash_sweep_results.py <raw dir> <sweep log> <re-run raw dir> <re-run log> <memory log>

Each run: the repo, its era (repos.txt), first run or re-run, the commit whose code it ran (by its start time: the
install is editable, and the sweep was paused for every change), its seconds, its outcome, and from check's own
labels (scripts/claim_sweep.py measure) its deploys, those with no badge, safe and false claims; a crash, a traceback
beside a finished result; and the peak memory of the check's whole process tree (PSS, MB) where the sampler ran
(from 16:08:57), with the VM's other use at that moment.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import claim_sweep  # noqa: E402

# the code each run used, by when it started (commit times on Dec 7; README-only commits carry no code)
CODE = [("00:00:00", "cf42f73"), ("16:02:37", "2c7c4c6"), ("17:43:43", "4914130"), ("18:24:26", "9b7196e"),
        ("18:37:24", "dd747a2")]
SAMPLER_FROM = "16:08:57"


def code_at(t: str) -> str:
    return [c for start, c in CODE if t >= start][-1]


def runs(log: Path) -> list[dict]:
    """(target, start, end, stopped) from a runner log: 'HH:MM target: start (...)', then 'HH:MM target: N s' or
    'HH:MM target: stopped, memory under 2000 MB; not retried'."""
    out, open_ = [], {}
    for line in log.read_text().splitlines():
        m = re.match(r"(\d\d:\d\d) (\S+): (start|stopped|(\d+) s)", line)
        if not m:
            continue
        t, target = m.group(1), m.group(2)
        if m.group(3) == "start":
            open_[target] = t
        else:
            out.append({"target": target, "start": open_.pop(target), "end": t, "stopped": m.group(3) == "stopped"})
    return out


def peak(mem: list[list[str]], target: str, start: str, end: str) -> dict | None:
    rows = [r for r in mem if r[1] == target and start <= r[0][:5] <= end]
    if not rows or rows[0][0] < SAMPLER_FROM or start < SAMPLER_FROM[:5]:
        return None
    top = max(rows, key=lambda r: int(r[2]))
    return {"mb": int(top[2]), "processes": int(top[4]), "vm_other_mb": int(top[6]) - int(top[2])}


def main(raw: Path, log: Path, raw2: Path, log2: Path, memlog: Path) -> None:
    era = {}
    for line in (ROOT / "proof" / "crash-sweep" / "repos.txt").read_text().splitlines():
        if "@" in line and not line.startswith("#"):
            era[line.split("#")[0].strip()] = line.split("#")[1].split()[0]
    mem = [r.split("\t") for r in memlog.read_text().splitlines() if r.count("\t") >= 7]
    results = []
    for kind, rawdir, logfile in (("first run", raw, log), ("re-run", raw2, log2)):
        for r in runs(logfile):
            # the log has minutes; the sweep was paused for every change and resumed after its commit, so a run that
            # started in a commit's minute ran that commit's code (bradtraversy/myflaskapp at 16:02, after 2c7c4c6)
            row = {"repo": r["target"], "era": era[r["target"]], "run": kind, "code": code_at(r["start"] + ":59"),
                   "started": r["start"]}
            p = peak(mem, r["target"], r["start"], r["end"])
            if r["stopped"]:
                row.update(outcome="stopped by the runner's memory guard (under 2,000 MB available); not retried",
                           crash=False, traceback=False, peak=p)
                results.append(row)
                continue
            body = json.loads((rawdir / (r["target"].replace("/", "__").replace("@", "__") + ".json")).read_text())
            row["seconds"] = body["seconds"]
            crash = body.get("crash")
            if crash and body.get("code") == 2:
                row["outcome"] = ("nothing the graph covers (exit 2)" if "nothing the graph covers" in crash
                                  else "refused in one line (exit 2): " + crash.strip().splitlines()[-1][:160])
                row.update(crash=False, traceback=False)
            elif crash:
                row.update(outcome="crash", crash=True, traceback="Traceback" in crash)
            else:
                m = claim_sweep.measure(body)
                row.update(outcome="plan", deploys=m["deploys"], no_badge=m["unbadged"], safe=m["safe"],
                           false_claims=m["unbadged_fails"], crash=False, traceback=bool(body.get("stderr_traceback")),
                           limit_hit=any("budget ran out" in (x.get("detail") or "")
                                         for x in ((body.get("verify") or {}).get("rounds") or [{}])[-1].get("rows") or []))
            row["peak"] = p
            results.append(row)
    (ROOT / "proof" / "crash-sweep" / "results.json").write_text(json.dumps(results, indent=1) + "\n")
    print(len(results), "runs")


if __name__ == "__main__":
    main(*(Path(a) for a in sys.argv[1:6]))
