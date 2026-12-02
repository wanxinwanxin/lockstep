# How Lockstep plans

Deep material moved out of the README: what the step flags mean, the example plan in full, the search, and how each
edge is known. The README's [first screen](../README.md) has the short version.

## Step flags

A plan calls a step **declared compatible** when every pair of releases it touches is vouched for by the packages'
own metadata or by a cited curated fact. That is evidence, not a guarantee, so a step is flagged whenever it is not
enough:

- **LOCKSTEP:** no order of single upgrades works, so the step moves several components in one deploy, and says why.
- **BREAKING:** the step crosses a release that changes an API ([`data/curated/breaking.yml`](../data/curated/breaking.yml):
  Django 3.0, 4.0 and 5.0, NumPy 1.24 and 2.0, pydantic 2, SQLAlchemy 2.0, pandas 2.0, Pillow 10, Celery 5, Flask 2.0,
  2.3 and 3, Channels 4, Wagtail 3, 5 and 6, Python 3.12, Express 5, webpack 5, Create React App 5, ESLint 9), with its
  migration notes. Your code may have to change.
- **TEST:** the step relies on support the package's requirements allow but its classifiers never declared; or it
  moves a library to a new major version that `breaking.yml` has no notes for (semver: the API may change; not for
  runtimes, databases, OS releases or calendar versions); or a pin outside the graph doesn't declare what the step
  moves to (below).
- **UNVERIFIED:** the step moves a version older than the graph covers into the graph; test it by hand.
- **BLOCKED:** the independent resolver can't install the step with the project's other pins (below).

### Checked against your own pins

The graph knows the catalog's packages; a real project pins others too. `lockstep plan` (CLI and MCP) therefore
checks each step against the project's whole pin file, as the scanner read it (`Stack.pins`), in
[`lockstep/pins.py`](../lockstep/pins.py):

1. **What the graph's releases need of your other pins.** Each release records its requirements on packages outside the
   catalog (`Release.needs`, from PyPI). When a step moves to a release your pin falls short of, the step raises the
   pin in the same deploy (`also:`), or reports a conflict raising can't fix.
2. **Your other pins' own metadata.** At each step, every pin outside the graph is read from its PyPI metadata with the
   same rules the graph is built with, against what the step moves: TEST when it doesn't declare the new version,
   *not checked* when it says nothing (a "Framework :: Django" package with no Django versions). Components in the graph
   that declare nothing about a framework they plug into are listed the same way.
3. **An independent resolver.** `uv pip compile` resolves the whole pin set with the step applied, for Linux and the
   step's Python. A step it can't resolve is **BLOCKED** and names the pin in the way. A package whose metadata can
   only come from a build that fails today (an old source release) is left out and named in a note.

Each step also prints the requirement lines it changes (`pin:`, and `edits` in the JSON and MCP): the newest patch
of each release line it moves to, plus any pin it raises. They are the lines the resolver checked, so a person or an
agent can paste them as one deploy. They are built even when the checks don't run.

Without uv or the network, or with `--no-check`, the steps say these checks didn't run; nothing is reported as checked
that wasn't. The committed example plans carry their results (`lockstep build --plans`), so the explorer shows them
per step. Mock judge 2's own repo, `justdjango/django-ecommerce@260952e753` (2020), is the case that motivated this:

```
$ lockstep plan je --until 2027-12-01                      (trimmed)
  8. Upgrade: django-allauth 0.39 → 0.54
      pin: django-allauth==0.54.0
  9. Upgrade: Django 2.2 → 3.0  BREAKING: test it
      pin: django==3.0.14
      not checked: django-countries 5.3 says nothing about which Django versions it supports
      not checked: django-crispy-forms 1.7 says nothing about which Django versions it supports
  …
  18. Upgrade: Django 4.1 → 4.2
      pin: django==4.2.30, sqlparse>=0.3.1
      also: sqlparse 0.2.4 → >=0.3.1, which Django 4.2 requires
  …
  note: Resolver check (uv pip compile, independent of the graph): every step's whole pin set resolves for Linux and
        its Python.
```

Before, the plan went Django 4.1 → 4.2 with `sqlparse==0.2.4` still pinned, which pip rejects, and said every later
step was checked. django-allauth 0.39.1 declares Django up to 2.2 (by classifier; its `install_requires` says only
`Django >= 1.11`) and imports `django.utils.six`, which Django 3.0 removed: now that the catalog has the Django and
Flask plugins, the plan moves it first.

A lockstep step and two breaking releases, from the illustrative `dashboard-2022` example:

```
$ lockstep plan dashboard-2022 --until 2027-12-01                (an illustrative Ubuntu 22.04 VM; trimmed)
 10. Upgrade the OS: Ubuntu 22.04 → 24.04, Node.js 12 → 18, PostgreSQL 14 → 16, Python 3.10 → 3.12
     — in lockstep with Create React App (react-scripts) 4 → 5  LOCKSTEP  BREAKING: test it
     why: Lockstep: react-scripts 4.0.3 does not support Node.js 18 (declares Node.js 10–16; issue-tracker);
          react-scripts 5.0.1 does not support Node.js 12 (declares >=14.0.0; engines) — so both change in one deploy.
     why: Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. …
```

And `why`, which answers with a path through the graph:

```
$ lockstep why priya-shop django=5.2                       (source URLs trimmed)
django-5.2 on stack priya-shop: blocked
  ✗ needs PostgreSQL 14 and higher; you run PostgreSQL 12  [django-docs]
      your PostgreSQL comes from the OS: Ubuntu 22.04 is the first release that ships PostgreSQL 14 (postgresql-14 14.2-1ubuntu1)
  ✗ needs Python 3.10–3.14; you run Python 3.8  [classifier]
      your Python comes from the OS: Ubuntu 22.04 is the first release that ships Python 3.10 (python3-defaults 3.10.4-0ubuntu2)
  and moving to it would break:
  ✗ djangorestframework-3.12 declares Django 2.2, 3.0, 3.1  [classifier]
```

### Time budget

A plan gets 30 s (`lockstep plan --budget SECONDS`; MCP `budget`), the set-aside fallback below included. Inside it the
exact search hands over to the faster one after 4 s once past 8,000 states, and after 12 s in any case; each faster
attempt gets 5 s; after strict searches that ran out of budget the relaxed exact search is skipped; and 6 s are kept back
so the last-resort search always runs. Past the budget, `lockstep plan` returns the best plan found so far, says which
part was cut short, and gives the command for a longer search (wger 2.0: the last-resort plan in 30 s, the set-aside
plan with `--budget 180`). The CI-proven example plans finish long before any of these limits and are unchanged.

### When a plan struggles

The exact search hands over to a faster weighted one when it runs out of budget, and says so. On a big Django app the
interleaving of many plugins' moves with each Django stepping stone can outgrow both; rather than end in the last
resort (undeclared support anywhere, with every Django step flagged TEST), [`lockstep/aside.py`](../lockstep/aside.py)
plans the core (OS, runtimes, databases, frameworks, and the libraries not tied to the framework), adds the plugins
back one at a time with a quick trial search, and sets aside the ones that don't fit. The rest is one plan; each
set-aside plugin gets a `TEST (set aside)` note naming the release that runs with the plan's end state, and the resolver
still checks its pin as written. On wger 2.0 (22 components): 26 deploys with 1 TEST step and 4 of its 8 Django plugins
set aside, instead of 14 deploys with every Django step TEST. It doesn't rescue every stack: PostHog 1.10 and taiga-back
6.0 (70 and 30 components) still run out of budget and say so. The browser planner keeps the last-resort message.

## The plan for priya-shop

`lockstep plan priya-shop --until 2027-12-01` (goal: nothing past end of life before 2027-12-01, no deprecated packages):

| # | Step | Flags | Why now (first reason; `lockstep plan -v` shows them all) |
|---|---|---|---|
| 1 | Pillow 8.4 → 10.4 | BREAKING, TEST: major version | Must happen before step 14: Pillow 8.4.0 does not support Python 3.12. Why not Pillow 11.0.0: it does not support Python 3.8, which the stack runs at this step |
| 2 | Gunicorn 20.0.4 → 23.0 | TEST: major version | Must happen before step 9: Gunicorn 20.0.4 does not support Python 3.10. Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step |
| 3 | Celery 5.0 → 5.5 |  | Must happen before step 9: Celery 5.0.5 does not support Python 3.10. Why not Celery 5.6.3: it does not support Python 3.8, which the stack runs at this step |
| 4 | psycopg2-binary 2.8.6 → 2.9.10 |  | Must happen before step 9: psycopg2-binary 2.8.6 does not support Python 3.10. Why not psycopg2-binary 2.9.12: it does not support Python 3.8, which the stack runs at this step |
| 5 | Django REST framework 3.12 → 3.15.1 |  | Must happen before step 6: Django REST framework 3.12.4 does not support Django 4.0. Why not Django REST framework 3.15.2: it does not support Django 3.2, which the stack runs at this step |
| 6 | Django 3.2 → 4.0 | BREAKING | Django 3.2 is past end of life (2024-04-01). Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone |
| 7 | Django 4.0 → 4.1 |  | Django 4.0 is past end of life (2023-04-01). Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone |
| 8 | Django 4.1 → 4.2 |  | Django 4.1 is past end of life (2023-12-01). Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone |
| 9 | **OS:** Ubuntu 20.04 → 22.04, PostgreSQL 12 → 14, Python 3.8 → 3.10 |  | Ubuntu 20.04 is past end of life (2025-05-31). Ubuntu upgrades go one LTS at a time, so Ubuntu 22.04 is a stepping stone |
| 10 | Django REST framework 3.15.1 → 3.17 |  | Must happen before step 12: Django REST framework 3.15.1 does not support Django 5.1. Why not Django REST framework 3.18.3: it does not support Django 4.2, which the stack runs at this step |
| 11 | Django 4.2 → 5.0 | BREAKING | Django 4.2 is past end of life (2026-04-07). Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone |
| 12 | Django 5.0 → 5.1 |  | Django 5.0 is past end of life (2025-04-02). Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone |
| 13 | Django 5.1 → 5.2 |  | Django 5.1 is past end of life (2025-12-03) |
| 14 | **OS:** Ubuntu 22.04 → 24.04, PostgreSQL 14 → 16, Python 3.10 → 3.12 | BREAKING | Ubuntu 22.04 reaches end of life on 2027-06-01, before your goal date 2027-12-01 |
| 15 | webpack 4 → 5 | BREAKING | Must happen before step 17: webpack 4.47.0 does not support Node.js 24 |
| 16 | Replace node-sass 4 → Dart Sass (sass) 1.99 |  | Node Sass is deprecated (npm deprecation notice and README). Dart Sass, the `sass` package, is the drop-in replacement |
| 17 | Node.js 14 → 24 |  | Node.js 14 is past end of life (2023-04-30) |

## How the planner works

1. One Cypher query per relationship type pulls the compatibility subgraph around the stack's products out of Relate.
2. A small constraint search picks the end state. The OS, runtimes, databases and frameworks take the smallest jump
   that is supported on the goal date, and every pair of releases in the end state must be compatible.
3. A* search over stack states toward that end state. A move is one deploy: bump one component, step the OS to its next
   LTS (which also moves every runtime the stack takes from the OS), or replace a deprecated product. A state is valid
   when every `REQUIRES` edge between its releases is met by a `COMPATIBLE_WITH` edge, or the two releases already run
   together today.
4. Products follow their own documented upgrade path, stored on the `Product` node with its source. Django's and
   Wagtail's docs recommend one feature release at a time, Ubuntu goes one LTS at a time. `--jump` lifts the
   Django/Wagtail rule.
5. When a bump breaks an edge that only a simultaneous bump can fix, the move carries both: a **lockstep** step. A
   lockstep costs as much as ten deploys, so it appears only when nothing else works. The heuristic spots unavoidable
   locksteps (no chain of releases bridges the gap) and the release lines still to pass, which keeps the search fast.
6. If no end state is compatible using declared support only, the planner allows `UNDECLARED` edges: a package whose
   requirements allow a newer release that its classifiers don't declare. Each step that relies on one is marked
   **TEST**, and the plan says which pair to test, or which package to replace.
7. Versions are checked against what packages declare, but a declared-compatible upgrade can still break your code. A
   step that crosses a **breaking release** (`data/curated/breaking.yml`: NumPy 2.0, pydantic 2, SQLAlchemy 2.0, pandas
   2.0, Pillow 10, Celery 5, Flask 3, Channels 4, Django 4.0 and 5.0, Wagtail 3, 5 and 6, Python 3.12, Express 5, webpack 5, CRA 5, ESLint 9) is
   flagged BREAKING with the migration notes, and costs more, so the planner crosses one only when the goal needs it
   (a FastAPI app keeps pydantic 1.10 when it can).
8. A version older than the graph covers (FastAPI 0.54) is never dropped: the plan's first step moves it to the
   oldest release that fits the rest of the stack, flagged UNVERIFIED, and every later step is checked.
9. Products that share no edges (the Python server and the Node.js frontend build) are planned as separate tracks.
   When the exact search runs out of its budget (stacks with a dozen libraries that can move in any order), a weighted
   search (A* with the heuristic counted three, then eight times) finds a plan. Lockstep and TEST moves are weighted
   the same, so it still avoids them, and the plan says a shorter one may exist. `UNDECLARED` edges are used only
   between the products the end state needs them for.
10. Each step is explained by replaying the plan: if this release had stayed, which later step would have broken which
   edge? And for a library that stops short of its newest release: which edge rules out the next one?
11. `--save` writes the plan into the graph as `Step` nodes. `lockstep done` marks a step done (in order, unless
   `--force`) and moves the stack's `USES` edges.

**Release lines and their parts.** A `Release` node is a release line (Django 4.2, Pillow 12.3), described by its
latest patch. When a later patch *drops* support that an earlier patch declared, the line is split, and each part is
named after its last patch. DRF 3.15 becomes `3.15.1` (Django 3.0–5.0) and `3.15.2` (Django 4.2–5.0); psycopg2-binary
2.9 becomes five parts as its wheels drop old Pythons. A version pinned in a project resolves to the part that contains it.

Example of point 6, from the real `wagtail/bakerydemo` (2021): django-storages has no release that declares Django 5.2,
because its newest release, 1.14.6, declares Django up to 5.1. So that plan marks the Django 5.1 → 5.2 step *"TEST:
django-storages 1.14.6 does not declare Django 5.2 … but its requirements allow it"*. It is also 37 steps long, because
Wagtail goes one feature release at a time from 2.13 to 7.4 (and no Wagtail release is supported until the goal date,
which the plan says).

## Evidence levels

Every `COMPATIBLE_WITH` edge says how it is known:

| evidence | meaning |
|---|---|
| `wheel` | PyPI has a CPython wheel for that Python version (binary packages: no wheel, no install) |
| `classifier` | the package declares `Programming Language :: Python :: 3.x` / `Framework :: Django :: x.y` |
| `requires_python`, `requires_dist` | the release metadata's version specifiers |
| `engines` | npm `engines.node` |
| `django-docs` | the Django release's database notes ("Django supports PostgreSQL 14 and higher", "… MySQL 8.0.11 and higher") |
| `readme-matrix`, `issue-tracker` | curated, cited facts the registries get wrong |
| `breaking` (a property on the first release of a line) | the release changes an API; steps that cross it are flagged BREAKING with its migration notes |
| `UNDECLARED` (a separate edge type) | the package's requirements allow the release, but its classifiers stop earlier. Used only when nothing declared works, and always flagged |

Pairs that already run together in your stack count as compatible even if no edge vouches for them;
`lockstep status` lists them.
