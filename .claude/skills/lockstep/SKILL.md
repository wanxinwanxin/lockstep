---
name: lockstep
description: Plan the order of upgrades for a project's OS, runtimes, database, frameworks and packages with Lockstep, a Relate compatibility graph (Ubuntu, Debian, Python, Node.js, PostgreSQL, Django and common PyPI/npm packages). Use before upgrading dependencies, moving off end-of-life versions, bumping Python/Node/Django/PostgreSQL or the base OS, or when an upgrade fails with "requires Python >=" or an engines error. Also answers "why can't I move to X?".
---

# Lockstep: upgrade in an order that keeps the stack working

Lockstep keeps a graph of releases and the edges between them: `REQUIRES`, `COMPATIBLE_WITH` (with evidence and a
source URL), `SHIPS` (an OS release ships a runtime), `NEXT` and `REPLACED_BY`. It plans the fewest deploys so that
**every intermediate stack is compatible**, and it explains each step with the edges that force it.

Use the `lockstep` MCP tools when they are available (ten: `lockstep_scan`, `lockstep_stacks`, `lockstep_status`,
`lockstep_why`, `lockstep_plan`, `lockstep_steps`, `lockstep_mark_done`, `lockstep_verify`, `lockstep_prove`,
`lockstep_cypher`). Otherwise use the CLI from a Lockstep
checkout: `<lockstep>/.venv/bin/lockstep ...` (same names: `scan`, `status`, `why`, `plan`, `steps`, `done`, `query`).

## Workflow

1. **Scan** the project into a stack: `lockstep_scan(target="<project dir>", name="<name>", save=true)`
   (CLI: `lockstep scan <dir> --name <name> --save`). Check the components it found. If Python or PostgreSQL
   come from the server's OS packages (apt), say so with a `lockstep.yml` in the project:
   `components: {python: {cycle: "3.8", provided_by: os}}`, then scan again.
2. **Status**: `lockstep_status(stack)` lists what is past end of life.
3. **Plan**: `lockstep_plan(stack, until="<goal date>", save=true)`. Read each step's `why` and `safe` lines (`safe`
   lists what the packages declare compatible; it is not a guarantee).
   Steps with `lockstep: true` must change all their components **in one deploy**. Never split them.
   Steps with `breaking` cross a release that changes an API (NumPy 2, pydantic 2, Python 3.12, …): read the linked
   migration notes and change the code before or with the version bump. Steps with `untested` rely on support nobody
   declared, `major` steps move a library to a new major version with no migration notes in the graph (read its
   changelog), and `unverified` steps move a version older than the graph covers: tell the person, and test these.
   Each step is also checked against the project's own pins: apply its `bumps` (pins a moved release needs, such as
   sqlparse for Django 4.2, or Werkzeug 2.3 for Flask 2.0) in the **same** deploy; treat `outside_test` like `untested`; and
   if `resolver.status` is `blocked`, the step won't install as planned: fix the pin it names first, and tell the
   person. `unchecked_pins` lists pins nothing could check at that step: say so rather than calling the step safe.
   Before you change anything, run `lockstep_verify(stack)` (minutes): it installs and imports every step in a
   throwaway venv. `resolver: ok` in the plan only means uv found versions; verify is what shows a step imports.
   A step that fails there is re-planned around (FAILS_WITH); tell the person about any step that still fails or
   that couldn't be checked (uv can't provide that Python here, or this machine can't build a package). A failure
   in a package outside the graph comes with a `hint`: raise the pin to the release it names (in that step), or
   replace or remove the package first.
   A step whose `action` is `remove` ("Replace or remove X first") has no version moves: it is a code change, its own
   deploy, before the step that needs X gone. From a shell, `lockstep check <repo>` does scan, plan and verify at once.
4. **Execute one step at a time**: change only that step's versions (requirements, package.json, Dockerfile, CI
   images), run the tests, then `lockstep_mark_done(stack, n)`. A step's `edits` are the exact Python requirement
   lines it changes (`django==4.2.30`, `sqlparse>=0.3.1`, or `react-scripts@5.0.1` for npm); a `remove x` edit drops
   that line. One deploy may upgrade several unrelated libraries at once (the planner merges plain library bumps);
   apply them together. Requirements only in development files (`dev` in the result: black, pytest,
   django-debug-toolbar from `requirements/local.txt`) are set aside: no step moves them, and a note says which release
   of each fits the end state; bump them after the last step. Do not bump other components "while you are at it":
   the order is what keeps every intermediate stack compatible.
5. If someone asks "why not jump straight to X?", call `lockstep_why(stack, "django=5.2")` and quote the blocking
   edges and their sources.

## Rules

- Quote the evidence (`wheel`, `classifier`, `django-docs`, `engines`, `issue-tracker`, ...) and the source URL
  when you explain a step. Do not invent compatibility claims the graph does not make.
- A pair the graph cannot vouch for but that already runs in the project counts as compatible ("runs today").
- If the plan reports a problem (no safe order), tell the person and offer the two levers: a later goal date, or
  installing the runtime yourself instead of from the OS packages.
- Products outside the catalog are not planned by the graph; a plan checks them only through their own metadata and
  the resolver, step by step. Say what was and wasn't checked instead of guessing.
