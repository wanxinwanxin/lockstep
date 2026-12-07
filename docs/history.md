# Evidence, with its history

The README keeps the current numbers short. This page keeps how they got there: earlier runs, what each one found,
and what changed because of it.

## As the README had it until Dec 3

### Evidence (proof, agent eval, coverage)

**Proof by installing.** CI deploys every intermediate stack of Lockstep's plans for four real repos and runs it, each
in its own job on the official `python:<version>` image and a `postgres:<version>` service ([results](../proof/RESULTS.md)):

- [testdrivenio/django-on-docker](https://github.com/testdrivenio/django-on-docker/tree/19554beaf1) (2020): **13 of 13
  stacks deploy and run** (the planned pins, Django's checks, migrations, two pages). The first run found a break the
  graph didn't know: psycopg2 2.9 breaks Django 3.0, which neither package declares
  ([Django #32856](https://code.djangoproject.com/ticket/32856)). It is now a curated fact.
- [wagtail/bakerydemo](https://github.com/wagtail/bakerydemo/tree/7803f451d2) (2021): **39 of 39 as fresh sites from
  each Wagtail's own template** (37 of 37 before Dec 6, when PostgreSQL began moving up with Django; 38 of 38 before
  adjacent library bumps were merged into one deploy); **its own 2021
  code breaks at 3 steps**. That code, unchanged, runs until the Django 4.0 step and then breaks
  where the plan now says BREAKING: Django 4.0 (`url()`), Wagtail 5.0 (`wagtail.core`), Wagtail 6.0 (ModelAdmin), three
  flags this proof added.
- [MLH/mlh-hackathon-flask-starter](https://github.com/MLH/mlh-hackathon-flask-starter/tree/94ce6a8fb7) (2019, a Flask
  app): **12 of 12 stacks install their whole pin set and serve the home page**, from Python 3.6 and Flask 1.0 to Python
  3.12 and Flask 2.2 (with Werkzeug, Jinja2, itsdangerous and MarkupSafe in one deploy). The app's own code, unchanged.
- [greyli/albumy](https://github.com/greyli/albumy/tree/dfb591fd50) (a 2021 Flask photo app): **7 of 7 stacks
  run `create_app()` and serve three pages**, planned through `lockstep verify`, so the pins carry what verify found by
  installing (flask-whooshee 0.9.1 for Flask-SQLAlchemy 3.1; flask-moment 1.0.6 and watchdog 7 without pathtools for
  Python 3.12). Its first CI run found the pathtools build that verify had missed (a cached wheel), now fixed.

The naive upgrade, the end state in one deploy, doesn't install for any of them.

**Agent eval.** Claude Code (Sonnet) planned the upgrade of 6 old projects (5 real 2020–21 repos) with and without
Lockstep's MCP server and skill; a script with no LLM checked every intermediate stack
([protocol](../experiments/agent-eval/PROTOCOL.md), committed before the first run). The first row is independent of
Lockstep's graph; the others use it. The evening re-run, approved after Lockstep learned two breaks, ran under an
amendment committed beforehand ([results, transcripts](../experiments/agent-eval/RESULTS.md)):

| | Claude Code + web | + Lockstep, morning | + Lockstep, evening re-run |
|---|---|---|---|
| Stacks `uv pip compile` can't resolve (independent of Lockstep's graph) | 4 of 69 | 0 of 102 | **0 of 104** |
| Django and Wagtail feature releases skipped against their docs | 29 | 0 | **0** |
| Plans the graph of their run passes (the goal met, every pair at every step declared compatible; pre-registered) | 3 of 6 | 5 of 6 | **5 of 6** |
| Plans today's graph passes (stricter since Dec 2: bare `>=` bounds, wheel-checked breaks) | 1 of 6 | 2 of 6 (was 3) | **4 of 6** (was 5) |
| Cost and time, 6 runs | $1.16, 8.9 min | $0.65, 2.5 min | **$0.69, 2.2 min** |

No fully declared plan exists for the sixth project (bakerydemo); the best is one pair flagged TEST. The grader replays
only pins of packages in Lockstep's catalog, so widening it (below) let both checks see more of the plans without
Lockstep: uv went from 1 to 4 of 69 (MarkupSafe 2.0.1 with Werkzeug 2.2.3), the plans today's graph passes from 3 to 1 of 6. The
stricter graph of Dec 2 (a bare `>=` bound counts only for the majors that existed when it was written) flags both
Lockstep runs' plans for one project: they keep Channels 3.0 through Django 4.0–5.0, which its `Django>=2.2`, written
before Django 4, doesn't declare. Lockstep's own plan for it moves Channels instead, and the graph passes it (5 of 6 overall).

**Coverage.** The graph plans **47% of the packages 12 real repos pin** (13% at first, 43% after the first widening,
47% with Django and Flask plugins), and 44% (14%, 41%) on 6 more repos that played no part in choosing the catalog
([coverage](coverage.md)). Pins outside the graph are still checked at each step, by their own metadata and uv.


### On repos it hasn't seen (as of Dec 2)


The example stacks are planned in full and proven in CI. A repo Lockstep hasn't seen gets a rougher plan, and the plan
says where:

- **Only what the graph covers is planned:** about half of what real repos pin (47% on 12 repos, 44% on 6 it wasn't
  tuned on). The rest stay at your pins, checked at each step against their own PyPI metadata and by uv, not moved.
- **Big stacks run out of the 30 s budget.** The plan then says so and plans the spine first (OS, runtimes, databases and
  Django; Flask counts as a library), adding back the libraries that fit and setting the rest aside, each with a note naming the release
  that runs with the end state. 18F/calc (Django 1.11, 27 pins): Django 1.11 → 5.2 and Python 3.6 → 3.12 in 30 deploys,
  2 libraries set aside, in about a minute. On the biggest stacks (PostHog, wger) no library fits in the time left:
  the plan is the spine alone, with a note for each library. When the shortest-plan search runs out of states, a faster search's plan is used,
  and its big lockstep steps are split at breaking releases (greyli/bluelog: SQLAlchemy 2.0 gets its own deploy).
- **A pin with no release for the line a step needs** becomes one "Replace or remove X first" deploy before that step
  (calc's cg-django-uaa, which requires Django < 2.1; Flask-Script before Flask 2.0), and the steps after it are checked
  without it. A pin that a newer release fixes is raised in the step instead.
- **"Declared" is the packages' word, not a test.** `lockstep check` (or `verify`) installs and imports each step. A
  package that can't be built on your machine (no wheel, and no compiler or `pg_config`) is named "not checked" and the
  rest of the step is still imported. For a Django app, every pinned Django app goes into `INSTALLED_APPS` of a minimal
  project, `django.setup()` runs, and each app's `models`, `urls` and `views` are imported (justdjango/django-react-ecommerce:
  `rest_auth.urls` fails on Django 4.0, `from django.conf.urls import url`). Steps with modules that need a configured
  app are counted apart, never as passing. The stack as it is is checked first: what it already fails on is reported
  as "not caused by this plan", and doesn't make later steps count as failing. A package outside the graph that fails gets a tested fix (raise flask-moment
  0.9 to 1.0.6; drop pathtools by raising the watchdog that needs it), and the next round's plan carries it in that
  step's pin line, then installs and imports again: on greyli/albumy, all 5 steps by round 3, and CI runs its
  `create_app()` at every step. verify imports; only CI's example checks run an app.
- **Deploys stay small, and development tools stay out.** A deploy upgrades at most 5 unrelated packages (a lockstep
  takes what it needs); linters, formatters and test runners (pylint, isort, black, flake8, pytest, coverage, mypy,
  pre-commit, …) are set aside by name even when `requirements.txt` pins them (since Dec 7, not one the app's own code or
  settings load: colossus's django-debug-toolbar); and no fix ever lowers a pin.
- **Flask apps get a framework plan.** Flask's lines from 0.10 are in the graph, and Flask anchors a plan as Django
  does. Flask has no end-of-life dates (Pallets fixes only its latest feature line), so when the plan for the stack as
  it is can only come from the last resort, it aims Flask at its newest line and searches again
  (cosmic-byte/flask-restplus-boilerplate: Flask 0.12 → 3.1, with Flask-Script replaced or removed first). Dead
  packages with a cited successor are replaced in a step of their own (django-rest-auth → dj-rest-auth, before Django
  4.0, which breaks every release of it).
- **A package a deploy drags along takes the oldest release that fits**, the bridge principle of DRF 3.15.1 applied to
  every rider: greyli/albumy's Flask 2.2 step takes Jinja2 3.0 and itsdangerous 2.0, not 3.1 and 2.2, which no longer
  have what its Flask extensions import. A kept pin a moved package needs a newer patch of is raised in that step's pin
  line (`click 7.1.1 → 7.1.2` under Flask 2.0.3), and `verify` installs that line.
- **JavaScript apps get less.** The plan moves what has an end of life (Node.js, and the tools that need a newer one);
  React, React Router or Redux majors with no end-of-life date are listed under "Not planned", not called done. `check`
  can't find Node.js in many repos: `--set nodejs=<version>`. `verify` installs and imports Python packages only.
- **Results on nine repos scanned cold**, failures included: [Try it on other repos](try-other-repos.md).


## Graph counts over time

- Before a requirement with no upper bound counted only for the majors that had shipped when it was written:
  68,713 `COMPATIBLE_WITH` and 22,069 `UNDECLARED` edges.
- Dec 2: 178 release lines whose PyPI JSON shows no requirements (an sdist uploaded first: alembic 1.4–1.12) read their
  wheel's METADATA instead: 64,095 `COMPATIBLE_WITH`.
- Dec 2, late: Flask's lines from 0.10, Gunicorn's from 19.0, and four REPLACED_BY: 298 products, 4,294 releases,
  64,988 `COMPATIBLE_WITH`, 29,340 `UNDECLARED`.
- Dec 3, early: Flask-DebugToolbar and its Jinja2 3.1 break: 299 products, 4,300
  releases, 65,167 `COMPATIBLE_WITH`, 29,390 `UNDECLARED`.
- Dec 3, later: Flask-BabelEx, and three curated Flask-ecosystem breaks checked in the wheels (SQLAlchemy 1.4 with
  Flask-SQLAlchemy before 2.5; Werkzeug 2.1's removed `safe_str_cmp`; Flask 3.0's removed `_app_ctx_stack` and `Markup`): 300 products, 4,301 releases, 65,340
  `COMPATIBLE_WITH`, 29,374 `UNDECLARED`.
- Dec 3, the claim sweep: Python 3.12 breaks urllib3 before 1.26.5 and requests before 2.25 (vendored six):
  29,334 `UNDECLARED`, the rest unchanged.
- Dec 5: webpack 4.47.0 runs on Node.js 18 and later (its WebAssembly MD4), so the webpack 4 line, judged by its newest
  patch, gains Node.js 18–26: 65,349 `COMPATIBLE_WITH`, the rest unchanged.
- Dec 6: Flask-Migrate 3.0 removed `MigrateCommand`, the Flask-Script command apps register (checked in the wheels),
  so Flask-Script is replaced or removed before Flask-Migrate 3 (privacyidea v3.3 moved Flask-Migrate first).
  Flask-Script's releases gain a requirement on Flask-Migrate 2.1–2.7: 65,363 `COMPATIBLE_WITH`, the rest unchanged.
- Dec 6, later: Django's docs give each Django release a database floor with no ceiling ("PostgreSQL 10 and higher").
  Like a bare `>=` in package metadata, it now counts only for the database releases out by that Django release's
  end of life (Django 2.1 ended in December 2019: PostgreSQL up to 12). 266 Django → PostgreSQL, MySQL and MariaDB
  pairs became undeclared: 65,097 `COMPATIBLE_WITH`, 29,600 `UNDECLARED`. bakerydemo-2021's plan went from 36 to 38
  deploys, PostgreSQL moving up with Django (9.6 → 10 → 11 → 16) instead of 9.6 → 16 under Django 3.2, then
  Django 4.0 on PostgreSQL 16, which it never declared; the other example plans are unchanged.

## The naive baseline, dropped

CI used to run one more job per repo: the plan's end state in one deploy, on the start's Python. It never installed,
but that said little, because it kept the old Python (Django 5.2 doesn't run on Python 3.8 whatever the order). It was
dropped on Dec 3; the 68 stacks are the plans' own.
