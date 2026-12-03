# Try it on other repos

Nine real repos, scanned the way you would scan yours, and every one gets a plan: four of them big enough that the
full search finds no order in its 30 s budget, so the plan says so and plans the spine first (PostHog, wger, the
FastAPI Poetry app), or ends on the last-resort plan (CTFd). Re-run on Dec 2 evening, with spine-first plans and replace-or-remove steps. Each row is the real result of `lockstep scan <repo> --save` and `lockstep plan <name> --until 2027-12-01`, on a copy of the store.

| Repo, as of | What the scan reads | The plan |
|---|---|---|
| **Flask:** `CTFd/CTFd@2.5.0` (June 2020) | 33 components the graph covers (Python 3.7 on Alpine, Flask 1.1, Werkzeug 0.16, itsdangerous 1.1, Flask-SQLAlchemy, Flask-Migrate, Flask-Caching, flask-restx, flask-marshmallow, SQLAlchemy 1.3, boto3, MariaDB 10.4, webpack 4, node-sass, …) | 6 deploys in 27 s, from the last-resort search (it says so): the strict searches find no order for its 33 components even with `--budget 120`, so Python 3.7 → 3.12 keeps Flask 1.1 and its extensions on undeclared support, each such step flagged TEST. On the graph before Dec 2: 9 deploys in 8 s, every pair declared; the stricter rules since (a requirement with no upper bound counts only for the majors that existed) took that away, and setting libraries aside doesn't bring it back. An honest miss |
| **FastAPI:** `Netflix/dispatch@v20200702` (July 2020) | Python 3.8 on Debian 10, Node.js 12, and the Vue frontend's pinned tools: 15 components. FastAPI, SQLAlchemy, Uvicorn and 15 more are unpinned: listed and left out | 6 deploys, 3 s: Debian 10 → 11 → 12, Python 3.12 and ESLint 10 flagged BREAKING, Node.js 12 → 24; its development-only pins (black, pytest, flake8, …) stay out of the checks; uv resolves every Python step |
| **Django + Celery:** `PostHog/posthog@1.10.0` (July 2020) | 75 components, including the transitive pins of a pip-compiled requirements file | 11 deploys in 62 s (it used to end with no server plan): no order for all 37 server components fits the 30 s budget, so the plan says so and plans the spine first: Django 3.0 → 5.2 one feature release at a time and Python 3.8 → 3.12. None of its 35 server libraries fit in the time left, so all are set aside, each with a note naming the release that runs with the end state (a plan for the spine only, and it says so). 12 development-only requirements are set aside too |
| **Express:** `sahat/hackathon-starter@6.0.0` (January 2020) | Node.js 12, Express 4, Mongoose, Passport, Lodash, Moment, Multer, Pug, Mocha, …: 24 components | 3 deploys, 4 s: replace node-sass with Dart Sass first, then Node.js 12 → 24, then ESLint 6 → 10 (BREAKING, and TEST for the major versions with no notes) |
| **Django, with plugins:** `wger-project/wger@2.0` (May 2021) | 22 components, including its Django plugins (crispy-forms, formtools, compressor, cors-headers, filter, …); `~=` and `>=` ranges flagged; Python 3.8 and Node.js 10 from Ubuntu 20.04's apt | 13 deploys in 62 s, spine first: Django 3.1 → 5.2 one feature release at a time, Ubuntu 20.04 → 22.04 with its Python and Node.js. None of its 15 libraries and plugins fit in the time left, so each is set aside with a note (with `--budget 180` the plugins are tried one at a time instead). Its own `django-recaptcha~=2.0.6` needs Django < 4.0: the step that moves to Django 4.0 raises it to 4.1.0, the smallest release uv finds that installs (it used to BLOCK every step from there on). Steps are TEST where pins outside the graph don't declare the new Django |
| **Poetry:** `nsidnev/fastapi-realworld-example-app@9f1be60d9e` (February 2021) | `pyproject.toml` carets settled by `poetry.lock`: FastAPI, Uvicorn, pydantic, PyJWT, passlib, alembic, httpx, pytest, mypy, black, …: 15 components | 5 deploys in 61 s, spine first (its `poetry.lock` adds 20 components). The app's own `aiosql 3.2.0` pins `typing-extensions<4`: the step that brings typing-extensions 4 raises aiosql to 3.4.0, the smallest release that installs; `starlette`, pinned only in the lock file, is left out where it alone conflicts (FastAPI brings its own). Before the wheel-metadata backfill, alembic 1.12 had no typing-extensions edge, and every step was BLOCKED |
| **Django shop:** `justdjango/django-ecommerce@260952e753` (2020) | 13 components from one `requirements.txt` (Django 2.2, django-allauth 0.39, django-crispy-forms, django-countries, django-debug-toolbar, Pillow, Requests, …); no Python pinned anywhere, so Python 3.8 is assumed (Pillow 6.2 has wheels up to 3.8) and said so | 19 deploys, 13 s (was 26): Requests, idna, urllib3, certifi, pytz and django-allauth 0.39 → 0.54 share one deploy before Django 3.0 (0.39 declares Django up to 2.2 and imports `django.utils.six`, which 3.0 removed); the Django 4.2 step raises the repo's own `sqlparse 0.2.4` to `>=0.3.1`; one pair is TEST (defusedxml 0.6 on Python 3.12). Its debug-toolbar sits in the one requirements file, so it is planned, not set aside. uv resolves every step |
| **Flask starter:** `MLH/mlh-hackathon-flask-starter` (default branch, scanned Dec 2) | 20 components from one `requirements.txt` (Flask 1.0, Werkzeug 0.14, Jinja2 2.10.1, MarkupSafe 1.1, itsdangerous, click, SQLAlchemy 1.3, Flask-SQLAlchemy, alembic, psycopg2 2.7, Gunicorn, Requests, …); no Python pinned, so Python 3.6 is assumed (psycopg2 2.7.4 runs on nothing newer) and said so | 7 deploys, 9 s, every pair declared. Libraries first, on Python 3.6; then Flask 1.1 → 2.2 in one deploy with click 8, itsdangerous 2.1, Jinja2 3.1, Werkzeug 2.2 and MarkupSafe 2.1 (Jinja2 before 3.0 imports MarkupSafe's removed `soft_unicode`; Flask before 2.0 imports Jinja2's removed `Markup`, both checked in the wheels); then Python 3.8 → 3.12. uv resolves every step. Before Dec 2 the plan kept Jinja2 2.10.1 on Python 3.12, which can't import it |
| **Django + React:** `rrebase/knboard` (default branch, scanned Dec 2) | 30 components: Python 3.8, PostgreSQL 11, Django 3.1 with DRF, django-allauth, django-filter, django-extensions, django-model-utils; Node.js 12 with Create React App 3, ESLint 6, node-sass, TypeScript 3; black, django-debug-toolbar and pytest only in `requirements/local.txt` | 21 deploys in 28 s: the server track first (16 deploys, Django one feature release at a time, DRF via the 3.15.1 bridge), then the frontend (5). The development-only tools are set aside, with one note giving the releases that fit the end state. Before Dec 2 the server track ran out of the budget (34 deploys in 2 min 8 s with `--budget 180`) |

## How long planning takes

`lockstep plan <name> --until 2027-12-01`, timed as you would run it (pin checks on, default 30 s budget), on the 12 repos
of the coverage measurement, the 6 holdout repos, justdjango/django-ecommerce, the MLH Flask starter, knboard, and mock
judge 5's greyli/bluelog and 18F/calc and cburmeister/flask-bones, one at a time. Timed Dec 2 evening on a shared 4-core
ARM VM at a load average of 2 to 5 from other projects: on a quiet machine the short ones take about half as long. The
"spine first" rows take about a minute: 30 s for the full search, then up to 20 s for the spine and up to 10 s of
per-step checks.

| Repo | Plan time | Deploys | Notes |
|---|---|---|---|
| `testdrivenio/flask-on-docker@957eb97a1c` | 3.0 s | 6 |  |
| `testdrivenio/django-on-docker@19554beaf1` | 3.4 s | 12 |  |
| `testdrivenio/fastapi-tdd-docker@ec51c24ec3` | 3.4 s | 6 | 3 steps BLOCKED (black, uvicorn); development-only requirements set aside |
| `Netflix/dispatch@v20200702` | 3.5 s | 7 |  |
| `mdn/django-locallibrary-tutorial@02132ec8ed` | 3.5 s | 13 |  |
| `healthchecks/healthchecks@v1.19.0` | 3.8 s | 14 |  |
| `miguelgrinberg/microblog@a975ef6486` | 3.8 s | 0 |  |
| `sahat/hackathon-starter@6.0.0` | 3.8 s | 3 |  |
| `gothinkster/node-express-realworld-example-app@ba04b70c31` | 6.7 s | 1 |  |
| `greyli/bluelog` (default branch) | 8.5 s | 4 |  |
| `MLH/mlh-hackathon-flask-starter` (default branch) | 9.6 s | 7 |  |
| `testdrivenio/flask-react-aws@aa77294b5d` | 11.4 s | 11 | development-only requirements set aside |
| `justdjango/django-ecommerce@260952e753` | 13.7 s | 19 |  |
| `CTFd/CTFd@2.5.0` | 27.4 s | 6 | cut short at the budget, says so; last-resort plan |
| `rrebase/knboard` (default branch) | 28.1 s | 21 | development-only requirements set aside |
| `cburmeister/flask-bones@bc61f5c` | 28.9 s | 6 | last-resort plan: undeclared pairs flagged TEST; a replace-or-remove step for Flask-Script 2.0.6 |
| `wagtail/bakerydemo@7803f451d2` | 30.7 s | 32 | cut short at the budget, says so; last-resort plan |
| `testdrivenio/django-celery-project@c8d516ac6e` | 32.7 s | 13 | cut short at the budget, says so; last-resort plan |
| `18F/calc` (default branch) | 58.3 s | 30 | no order for the whole stack in 30 s, so the spine first; a replace-or-remove step for cg-django-uaa==1.3.0; a replace-or-remove step for django-uswds-forms==1.0.0; development-only requirements set aside |
| `taigaio/taiga-back@6.0.0` | 59.1 s | 16 | no order for the whole stack in 30 s, so the spine first; raises easy-thumbnails 2.7.0 → 2.8.1; development-only requirements set aside |
| `gothinkster/flask-realworld-example-app@4b95fb2227` | 60.9 s | 5 | no order for the whole stack in 30 s, so the spine first; raises jinja2 2.10 → 2.10.1, werkzeug 0.14.1 → 0.15.0, itsdangerous 0.24 → 2.2.0; development-only requirements set aside |
| `nsidnev/fastapi-realworld-example-app@9f1be60d9e` | 61.3 s | 5 | no order for the whole stack in 30 s, so the spine first; raises aiosql 3.2.0 → 3.4.0; development-only requirements set aside |
| `wger-project/wger@2.0` | 61.5 s | 13 | no order for the whole stack in 30 s, so the spine first; raises django-recaptcha 2.0.6 → 4.1.0 |
| `PostHog/posthog@1.10.0` | 61.8 s | 11 | no order for the whole stack in 30 s, so the spine first; development-only requirements set aside |

One of these still ends with BLOCKED steps, and says which pins: testdrivenio/fastapi-tdd-docker (its `black 22.8` needs
click 8 while its `uvicorn 0.13.4` needs click 7, both packages in the graph, conflicting through one neither pins). The
plan doesn't yet move a second package to fix that. And "spine first" on the biggest stacks (PostHog, taiga-back, wger)
is the spine alone: none of their libraries fit in the time left, so every one is set aside with its own note.

Coverage, measured on 12 real repos and 6 it wasn't tuned on (several of them above):
[How much of what real repos pin can Lockstep check?](coverage.md)

Scanning a repo you know, leave out what you don't want planned with `--exclude a,b` or a `lockstep.yml` (`exclude:`,
`components:`, `name:`; see the README's "Tuning a scan"), and run `lockstep check <repo>` to install and import each
step as well.

What the scanner can't use, it names in one line instead of guessing: a range or an unpinned package (a committed
`poetry.lock`, `Pipfile.lock`, `package-lock.json` or `yarn.lock` settles it), an image or a base OS outside the
catalog, and other ecosystems. `neo4j/neo4j-java-driver@5.0` gives *"bundle/pom.xml: Java (Maven) is outside the
catalog … not read"* and saves nothing. A repo that doesn't exist, or GitHub's rate limit, is one line too.

Query the same store with Cypher, from Python (`lockstep query`) or with the Relate CLI:

```bash
curl -sSfL https://relatedb.ai/install.sh | bash        # the relate CLI (or: download a binary from github.com/relatedb/relate/releases)
relate -d data/store --read-only "
  MATCH (t:Release {name:'django-5.2'})-[req:REQUIRES]->(p:Product)<-[:RELEASE_OF]-(cur:Release)<-[:USES]-(:Stack {name:'priya-shop'})
  WHERE NOT (t)-[:COMPATIBLE_WITH]->(cur)
  MATCH (os:Release)-[:SHIPS]->(ok:Release)<-[:COMPATIBLE_WITH]-(t)
  WHERE ok.product = p.name AND os.product = 'ubuntu'
  WITH p, cur, req, os ORDER BY os.released
  RETURN p.name AS blocked_on, cur.cycle AS you_run, req.spec AS needs, collect(os.name)[0] AS first_ubuntu_that_ships_it"
```
