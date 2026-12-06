# Agent eval results

Graded by `grade.py` (no LLM) as defined in [PROTOCOL.md](PROTOCOL.md). One run per task and condition. A plan **the graph passes** has the goal met, and every intermediate stack fully declared-compatible in Lockstep's graph (PROTOCOL.md, written first, calls it "safe"; `lockstep check` keeps *Safe* for a deploy where verify started the app).

| | A: Claude Code (Sonnet) + web | B: A + Lockstep MCP and skill (morning runs) | B2: B re-run with today's Lockstep | Lockstep alone (no agent) |
|---|---|---|---|---|
| **Plans the graph passes** (goal met, every intermediate stack fully declared-compatible) | **1 of 6** | **2 of 6** | **4 of 6** | **5 of 6** |
| Plans the graph passes if undeclared support holds | 4 of 6 | 4 of 6 | 6 of 6 | 6 of 6 |
| Goal met (nothing past end of life on 2027-12-01) | 6 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |
| Intermediate stacks with a broken edge | 4 of 69 | 7 of 102 | 0 of 104 | 0 of 94 |
| Untested pairs (UNDECLARED edges relied on) | 15 | 6 | 6 | 1 |
| Django/Wagtail feature releases skipped | 29 | 0 | 0 | 0 |
| Stacks uv could not resolve | 4 of 69 | 0 of 102 | 0 of 104 | 0 of 94 |
| Cost (notional, Claude Code) | $1.16 | $0.65 | $0.69 | $0.00 |
| Minutes | 8.9 | 2.5 | 2.2 | 0.0 |

## Per task

| task | condition | passes | goal | steps | broken stacks | untested | skips | uv fails | first issues |
|---|---|---|---|---|---|---|---|---|---|
| T1 | A | no | yes | 11 | 0 | 1 | 4 | 0/11 | step 6: djangorestframework-3.14 with django-4.2 |
| T1 | B | yes | yes | 17 | 0 | 0 | 0 | 0/17 |  |
| T1 | B2 | yes | yes | 17 | 0 | 0 | 0 | 0/17 |  |
| T1 | L | yes | yes | 13 | 0 | 0 | 0 | 0/13 |  |
| T2 | A | yes | yes | 7 | 0 | 0 | 5 | 0/7 |  |
| T2 | B | no | yes | 12 | 1 | 0 | 0 | 0/12 | step 2: django-3.0 with psycopg2-binary-2.9.10 (declares psycopg2-binary 2.7.4–2.8.6 (psycopg2 2.9 breaks Django's UTC check; Django 3.1 is the first release for psycopg2-binary 2.9)) |
| T2 | B2 | yes | yes | 12 | 0 | 0 | 0 | 0/12 |  |
| T2 | L | yes | yes | 12 | 0 | 0 | 0 | 0/12 |  |
| T3 | A | no | yes | 20 | 0 | 7 | 16 | 0/20 | step 2: django-storages-1.8 with python-3.9; step 2: whitenoise-5.0 with python-3.9 |
| T3 | B | no | yes | 37 | 0 | 2 | 0 | 0/37 | step 15: django-4.0 with postgresql-16; step 35: django-storages-1.14 with django-5.2 |
| T3 | B2 | no | yes | 37 | 0 | 2 | 0 | 0/37 | step 13: django-4.0 with postgresql-16; step 32: django-storages-1.14 with django-5.2 |
| T3 | L | no | yes | 38 | 0 | 1 | 0 | 0/38 | step 34: django-storages-1.14 with django-5.2 |
| T4 | A | no | yes | 9 | 0 | 4 | 0 | 0/9 | step 4: flask-sqlalchemy-2.5 with python-3.8; step 5: flask-sqlalchemy-2.5 with flask-2.2 |
| T4 | B | yes | yes | 7 | 0 | 0 | 0 | 0/7 |  |
| T4 | B2 | yes | yes | 7 | 0 | 0 | 0 | 0/7 |  |
| T4 | L | yes | yes | 6 | 0 | 0 | 0 | 0/6 |  |
| T5 | A | no | yes | 9 | 3 | 3 | 0 | 3/9 | step 3: werkzeug-2.2 with markupsafe-2.0 (declares MarkupSafe 2.1 (>=2.1.1)); step 3: uv: error: No solution found when resolving dependencies cause: Because werkzeug==2.2.3 depends on markupsafe>=2.1.1 and you require markupsafe==2.0.1, we |
| T5 | B | no | yes | 8 | 6 | 0 | 0 | 0/8 | step 3: react-scripts-4 with nodejs-24 (declares Node.js 10–16); step 4: react-scripts-4 with nodejs-24 (declares Node.js 10–16) |
| T5 | B2 | yes | yes | 10 | 0 | 0 | 0 | 0/10 |  |
| T5 | L | yes | yes | 8 | 0 | 0 | 0 | 0/8 |  |
| T6 | A | no | yes | 13 | 1 | 0 | 4 | 1/13 | step 7: channels-4.1 with django-3.2 (declares Django 4.2, 5.0); step 7: uv: error: No solution found when resolving dependencies cause: Because channels==4.1.0 depends on django>=4.2 and you require channels==4.1.0, we can conclude that yo |
| T6 | B | no | yes | 21 | 0 | 4 | 0 | 0/21 | step 11: channels-3.0.4 with django-4.0; step 12: channels-3.0.4 with django-4.1 |
| T6 | B2 | no | yes | 21 | 0 | 4 | 0 | 0/21 | step 11: channels-3.0.4 with django-4.0; step 12: channels-3.0.4 with django-4.1 |
| T6 | L | yes | yes | 17 | 0 | 0 | 0 | 0/17 |  |

## Graded at run time, and regraded today

The graph keeps learning. After the morning runs it gained two facts that break real deploys and that no package declares: psycopg2 2.9 breaks Django 3.0 (found by the CI proof in `proof/`), and react-scripts 4 can't build on Node.js 17+. Two morning B plans followed that day's graph and now fail the check. B2 re-runs condition B once per task with Lockstep as of the evening (see the amendment in PROTOCOL.md); the morning runs stay as they are.

| | A: Claude Code + web | B: + Lockstep, morning | B2: + Lockstep, evening | Lockstep alone, today |
|---|---|---|---|---|
| Stacks `uv pip compile` can't resolve (independent of the graph) | 4 of 69 | 0 of 102 | 0 of 104 | 0 of 94 |
| Plans the graph of their run passes (pre-registered) | 3 of 6 | 5 of 6 | 5 of 6 | 5 of 6 |
| Plans today's graph passes | 1 of 6 | 2 of 6 | 4 of 6 | 5 of 6 |
| Intermediate stacks with a broken edge, today's graph | 4 of 69 | 7 of 102 | 0 of 104 | 0 of 94 |
| Cost, time (6 runs) | $1.16, 8.9 min | $0.65, 2.5 min | $0.69, 2.2 min | $0 |

## Notes

- Plans with Lockstep are longer (102 intermediate stacks against 69) because they go through each Django and Wagtail feature release, as those projects' docs recommend. The baseline skipped 29 of them.
- T3 (bakerydemo) has no fully declared end state: no django-storages release declares Django 5.2. Every condition's best there is one untested pair, which Lockstep flags as a TEST step.
- Checks 1–4 use the same graph Lockstep plans with (see PROTOCOL.md), so they favour Lockstep; the uv column does not, and it is the only check here that is independent of Lockstep. uv resolves without the graph, but the grader replays only the pins of packages in Lockstep's catalog, so uv sees only those.
- The catalog widened from 46 to 192 products on Dec 1 (docs/coverage.md), so the grader now replays pins it used to skip. Condition A's plans pin two of the new packages, and both checks see more of their mistakes: uv can't resolve 4 of A's 69 stacks (was 1; T5-A pins MarkupSafe 2.0.1 with Werkzeug 2.2.3, which needs >=2.1.1), and A falls from 3 to 1 plans today's graph passes (T5-A that break; T4-A keeps Flask-SQLAlchemy 2.5, which declares Python up to 3.7, on 3.8 and 3.12). B, B2 and Lockstep's own plans are unchanged.
- Dec 2, evening: the graph got stricter. A bare `>=` bound in a package's requirements now counts only for the majors released when it was written (Channels 3.0.4's `Django>=2.2` predates Django 4), and four breaks checked in the published wheels are curated facts (MarkupSafe 2.1, Python 3.10, Jinja2 3.1 and itsdangerous 2.1 with older dependents). Regraded with it: B's and B2's T6 plans keep Channels 3.0 through Django 4.0-5.0, now 4 undeclared pairs each, so B falls from 3 to 2 and B2 from 5 to 4 plans today's graph passes; A stays at 1, Lockstep's own plans at 5 of 6 (94 stacks, down from 103, as adjacent library bumps now share a deploy). The uv row is unchanged.
- Dec 5: regraded with that day's code and graph. Lockstep's own plans: 92 stacks (was 94), still 5 of 6 passing, and no agent plan's grade changes. T1 is 13 deploys, not 14: webpack 4.47.0 runs on Node.js 18 and later (webpack#17628), so there is no webpack 5 step, and the Node.js step installs 4.47.0. T6 is 17, not 18: since Dec 4 (commit 475b480), a library whose only statement about Python is its classifiers is kept when every release that declares the new Python is past a breaking release, so Celery 4.4, which the start stack already runs undeclared on Python 3.9, stays instead of crossing Celery 5. The plans don't depend on machine load: T6 planned the same twice, and at each commit of a bisect.
- Dec 6: Django's docs give each Django release a database floor with no ceiling ("PostgreSQL 10 and higher"); read like a bare `>=` bound, it now counts only for the database releases out by that Django release's end of life. Regraded with it, no plan's grade changes. B's and B2's T3 plans run Django 4.0 on PostgreSQL 16 (which came out after Django 4.0's end of life), one more undeclared pair each. Lockstep's own T3 plan moves PostgreSQL up with Django (9.6 to 10, 11, then 16), 38 deploys: 94 stacks (was 92).
- Audit before publishing: the first grading counted 7 broken stacks in T1-A that were the grader's fault. psycopg2 2.9.10 declares Python 3.8, but the graph had grouped it with 2.9.11-2.9.12 by its Windows-only wheels. The graph now reads only Linux wheels, and every plan, A, B and Lockstep's own, was regraded with it.
- One run per cell: this is a small sample, not a benchmark.
