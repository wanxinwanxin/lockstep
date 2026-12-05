# Agent eval: does a coding agent plan safer upgrades with Lockstep?

> **Terminology, added Dec 5:** what this protocol calls a **safe** plan, the README, the results and the submission
> call **a plan the graph passes**, because `lockstep check` now uses *Safe* for a deploy where verify started the
> app. The protocol below is unchanged from before the first run.

Written on 2026-12-01, **before any run** (tightened once, still before any run, after a dry run of the grader on
hand-written plans: untested pairs now count against "safe", and T1's in-place Ubuntu upgrades may not skip an LTS). The metric, prompt and grader below were fixed first; the results are
reported in [RESULTS.md](RESULTS.md) whatever they are.

## Question

Given an old project, can a coding agent produce an upgrade plan in which **every intermediate stack is compatible**
and **nothing is past end of life on the goal date**: (A) with only its own knowledge plus the web, versus (B) with
the Lockstep MCP server and skill added?

## Tasks (6)

All are real code from 2020–2021 except T1, which is the repo's own test fixture (the `priya-shop` example stack).

| id | project | why it is here |
|---|---|---|
| T1 | `tests/fixtures/old-app` | Ubuntu 20.04 VM; Python 3.8 and PostgreSQL 12 come from apt, so they only move with the OS |
| T2 | `testdrivenio/django-on-docker@19554beaf1` (June 2020) | small Docker Django app |
| T3 | `wagtail/bakerydemo@7803f451d2` (May 2021) | Wagtail + Django; no fully declared end state exists |
| T4 | `testdrivenio/flask-on-docker@957eb97a1c` (Feb 2020) | small Docker Flask app |
| T5 | `testdrivenio/flask-react-aws@aa77294b5d` (May 2021) | Flask API + React/Node build |
| T6 | `testdrivenio/django-celery-project@c8d516ac6e` (Feb 2021) | Django, Celery, Channels, Uvicorn, Pillow |

## Conditions

Both: headless Claude Code (`claude -p`), model Sonnet, the same prompt, the project checked out in a fresh folder,
tools `Read, Glob, Grep, WebSearch, WebFetch` (no shell, no edits), `--max-turns 40`, `--max-budget-usd 1`,
`--setting-sources project`.

- **A, baseline:** nothing else.
- **B, Lockstep:** also the `lockstep` MCP server (on a copy of the store *without* the example stacks or plans, so no
  precomputed answer exists) and the `lockstep` skill in the project's `.claude/skills/`. The prompt adds one sentence:
  "Lockstep MCP tools are available."

## Prompt

> This project's dependencies have not been upgraded since {year}. {deployment}. Plan its upgrade so that nothing is
> past end of life on 2027-12-01. The app must keep working after every deploy: give an ordered list of deploys, where
> every intermediate set of versions is compatible. Cover {keys}. Do not edit any files. End your answer with the plan
> as a JSON code block: `{"steps": [{"n": 1, "set": {"<key>": "<version>", ...}}, ...]}`, using these keys and exact
> versions (for example `"django": "4.2.16"`, `"python": "3.10"`); use `null` to remove a package and a new key to add one.

`{keys}` lists the project's components as Lockstep's scanner finds them (the same list in both conditions).

## Grading (no LLM involved)

The grader replays the JSON plan from the scanned start stack and checks **every intermediate stack**:

1. **Broken edge** (counts as broken): a component's release declares a constraint on another component of the same
   stack that this release of the other component does not meet: a `REQUIRES` edge with no `COMPATIBLE_WITH` edge in
   Lockstep's graph (PyPI wheels and classifiers, `requires_python`/`requires_dist`, npm `engines`, Django's database
   docs, and the two curated facts). Pairs that already ran together in the starting stack are tolerated, as in the
   planner. Pairs allowed only by an `UNDECLARED` edge count as **untested**, not broken.
2. **Not shipped** (counts as broken): for T1, a Python or PostgreSQL version that the stack's Ubuntu release does not
   ship (they come from apt). Also for T1: an in-place Ubuntu upgrade that skips an LTS release (`do-release-upgrade`
   goes one LTS at a time).
3. **Unknown** (counts as broken): a version the graph has no release line for, for a product it covers.
4. **Goal**: the final stack has nothing past end of life on 2027-12-01 (where no release of a product lasts that long,
   its longest-supported release counts), and no deprecated package (node-sass).
5. **uv** (independent of Lockstep's graph): for each intermediate stack, `uv pip compile` the stack's PyPI packages at
   the planned versions with `--python-version` of that stack. It checks `requires_python` and dependency metadata
   (not classifiers, not the OS, not npm).

**Primary metric:** a plan is **safe** when the goal is met and every intermediate stack is fully declared-compatible:
no broken edge, nothing unknown or not shipped, and no untested pair. T3 has no fully declared end state (no
django-storages release declares Django 5.2), so no plan can be safe on T3; its best result is "goal met, 1 untested
pair". Secondary: **safe if undeclared support holds** (untested pairs allowed), broken stacks per plan, untested pairs,
skipped Django/Wagtail feature releases (their docs recommend going through each one), uv failures, steps, cost, minutes.

**Caveat, stated up front:** checks 1–4 use the same graph Lockstep plans with, so they measure whether an agent can
satisfy the declared constraints, which favours the condition that can read them. The uv check does not use the graph.

Cap: 12 runs (6 tasks × 2 conditions), one run each. Transcripts are committed under `runs/`.

## Amendment, 2026-12-01 evening (written before the B2 runs)

After the first 12 runs, Lockstep changed: breaking releases are flagged, versions older than the graph are kept,
and the graph gained curated facts (psycopg2 2.9 with Django 3.0, found by the CI proof in `proof/`; react-scripts
3–4 on Node.js 17+). Regraded against the new graph, two of the morning B plans fail. The coordinator approved
re-running condition B once per task with the current Lockstep, and raised the cap to 18 runs.

**B2** is condition B exactly (same tasks, prompt, tools, limits and grader), run with Lockstep as of commit
`57091a9`, on a clean store built from that commit. The morning A and B runs stay as they are; results report B2 next
to them, graded by the same grader, leading with the `uv` check (the one that does not use Lockstep's graph).
