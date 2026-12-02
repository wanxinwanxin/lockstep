# Try it on other repos

Nine real repos, scanned the way you would scan yours; eight get a plan (wger's is the last-resort plan,
cut short at the budget, and says so), and PostHog's 75 pins run out of the planning budget (the plan says so). Each row is the real result of `lockstep scan <repo> --save` and `lockstep plan <name> --until 2027-12-01`, on a copy of the store.

| Repo, as of | What the scan reads | The plan |
|---|---|---|
| **Flask:** `CTFd/CTFd@2.5.0` (June 2020) | 33 components the graph covers (Python 3.7 on Alpine, Flask 1.1, Werkzeug 0.16, itsdangerous 1.1, Flask-SQLAlchemy, Flask-Migrate, Flask-Caching, flask-restx, flask-marshmallow, SQLAlchemy 1.3, boto3, MariaDB 10.4, webpack 4, node-sass, …) | 9 deploys, 8 s, every pair declared (was 22 deploys, 22 s). One deploy bumps the libraries that still run on Python 3.7 (boto3, Flask-Caching, flask-marshmallow, flask-restx, SQLAlchemy 1.4, …) and raises CTFd's own `marshmallow 2.20.2` to `>=3.0.0`, which flask-marshmallow 0.15 requires. Then a real lockstep: Flask 1.1 → 2.2 with Werkzeug 2.2, itsdangerous 2.1, Flask-SQLAlchemy 3.0 and Flask-Migrate 4.1 in one deploy (BREAKING: Flask 2.0), then Python 3.7 → 3.8 → 3.12, MariaDB, ESLint, Dart Sass. uv resolves every Python step |
| **FastAPI:** `Netflix/dispatch@v20200702` (July 2020) | Python 3.8 on Debian 10, Node.js 12, and the Vue frontend's pinned tools: 15 components. FastAPI, SQLAlchemy, Uvicorn and 15 more are unpinned: listed and left out | 6 deploys, 3 s: Debian 10 → 11 → 12, Python 3.12 and ESLint 10 flagged BREAKING, Node.js 12 → 24; its development-only pins (black, pytest, flake8, …) stay out of the checks; uv resolves every Python step |
| **Django + Celery:** `PostHog/posthog@1.10.0` (July 2020) | 75 components, including the transitive pins of a pip-compiled requirements file | No server plan: an end state exists for its 37 server components, but the search runs out of the 30 s budget and says so, suggesting `exclude:` in a lockstep.yml; 12 development-only requirements are set aside. The resolver adds that PostHog's own 2020 pins don't resolve today: `kombu 4.6.10` needs `amqp>=2.6.0`, and it pins 2.5.2 (pip's old resolver let that through) |
| **Express:** `sahat/hackathon-starter@6.0.0` (January 2020) | Node.js 12, Express 4, Mongoose, Passport, Lodash, Moment, Multer, Pug, Mocha, …: 24 components | 3 deploys, 4 s: replace node-sass with Dart Sass first, then Node.js 12 → 24, then ESLint 6 → 10 (BREAKING, and TEST for the major versions with no notes) |
| **Django, with plugins:** `wger-project/wger@2.0` (May 2021) | 22 components, including its Django plugins (crispy-forms, formtools, compressor, cors-headers, filter, …); `~=` and `>=` ranges flagged; Python 3.8 and Node.js 10 from Ubuntu 20.04's apt | In 31 s (the 30 s budget), the last-resort plan: 14 deploys, each Django step TEST, with a note giving `lockstep plan wger --budget 180`. With that budget, in 93 s: 20 deploys, 2 TEST steps (django-extensions 3.2 with Django 5.0, django-storages 1.14.6 with Django 5.2); the full search ran out of budget with all 8 plugins, so 2 are set aside (cors-headers, crispy-forms), each with a TEST note naming the release that runs with the end state (on the earlier graph: 26 deploys, 4 set aside). The resolver finds a real blocker: wger's own `django-recaptcha~=2.0.6` needs Django `<4.0`, so the steps from Django 4.0 on are BLOCKED and name it |
| **Poetry:** `nsidnev/fastapi-realworld-example-app@9f1be60d9e` (February 2021) | `pyproject.toml` carets settled by `poetry.lock`: FastAPI, Uvicorn, pydantic, PyJWT, passlib, alembic, httpx, pytest, mypy, black, …: 15 components | 3 deploys, 3 s (was 15): the six development-only packages (black, mypy, pytest, …) are set aside with the releases that fit the end state, and the library bumps share one deploy. Every step is BLOCKED, naming the pin: the app's own `aiosql 3.2.0` pins `typing-extensions<4`, which FastAPI 0.124 and alembic 1.14 can't run with. Raise aiosql first |
| **Django shop:** `justdjango/django-ecommerce@260952e753` (2020) | 13 components from one `requirements.txt` (Django 2.2, django-allauth 0.39, django-crispy-forms, django-countries, django-debug-toolbar, Pillow, Requests, …); no Python pinned anywhere, so Python 3.8 is assumed (Pillow 6.2 has wheels up to 3.8) and said so | 19 deploys, 13 s (was 26): Requests, idna, urllib3, certifi, pytz and django-allauth 0.39 → 0.54 share one deploy before Django 3.0 (0.39 declares Django up to 2.2 and imports `django.utils.six`, which 3.0 removed); the Django 4.2 step raises the repo's own `sqlparse 0.2.4` to `>=0.3.1`; one pair is TEST (defusedxml 0.6 on Python 3.12). Its debug-toolbar sits in the one requirements file, so it is planned, not set aside. uv resolves every step |
| **Flask starter:** `MLH/mlh-hackathon-flask-starter` (default branch, scanned Dec 2) | 20 components from one `requirements.txt` (Flask 1.0, Werkzeug 0.14, Jinja2 2.10.1, MarkupSafe 1.1, itsdangerous, click, SQLAlchemy 1.3, Flask-SQLAlchemy, alembic, psycopg2 2.7, Gunicorn, Requests, …); no Python pinned, so Python 3.6 is assumed (psycopg2 2.7.4 runs on nothing newer) and said so | 7 deploys, 9 s, every pair declared. Libraries first, on Python 3.6; then Flask 1.1 → 2.2 in one deploy with click 8, itsdangerous 2.1, Jinja2 3.1, Werkzeug 2.2 and MarkupSafe 2.1 (Jinja2 before 3.0 imports MarkupSafe's removed `soft_unicode`; Flask before 2.0 imports Jinja2's removed `Markup`, both checked in the wheels); then Python 3.8 → 3.12. uv resolves every step. Before Dec 2 the plan kept Jinja2 2.10.1 on Python 3.12, which can't import it |
| **Django + React:** `rrebase/knboard` (default branch, scanned Dec 2) | 30 components: Python 3.8, PostgreSQL 11, Django 3.1 with DRF, django-allauth, django-filter, django-extensions, django-model-utils; Node.js 12 with Create React App 3, ESLint 6, node-sass, TypeScript 3; black, django-debug-toolbar and pytest only in `requirements/local.txt` | 21 deploys, 25 s: the server track first (16 deploys, Django one feature release at a time, DRF via the 3.15.1 bridge), then the frontend (5). The development-only tools are set aside, with one note giving the releases that fit the end state. Before Dec 2 the server track ran out of the budget (34 deploys in 2 min 8 s with `--budget 180`) |

## How long planning takes

`lockstep plan <name> --until 2027-12-01`, timed as you would run it (pin checks on, default 30 s budget), on the 12 repos of the coverage measurement, the 6 holdout repos, justdjango/django-ecommerce, the MLH Flask starter and knboard, one at a time on the build VM, on the store as committed (Dec 2, evening; load average about 2). **Median 8.0 s, maximum 37.5 s** (21 repos; on Dec 2 morning, with the earlier graph, median 5.7 s and maximum 41.4 s on 19). The slowest stop at the budget, say which part was cut short, and give the command for a longer search; the time over 30 s is opening the store and the pin checks. The budget is wall-clock: on a busier machine the borderline stacks (bakerydemo's cold scan, django-celery-project) can end on the last-resort plan instead, and say so.

| Repo | Plan time | Deploys | Notes |
|---|---|---|---|
| `gothinkster/node-express-realworld-example-app@ba04b70c31` | 2.7 s | 1 |  |
| `miguelgrinberg/microblog@a975ef6486` | 2.9 s | 0 |  |
| `testdrivenio/flask-on-docker@957eb97a1c` | 3.0 s | 6 |  |
| `nsidnev/fastapi-realworld-example-app@9f1be60d9e` | 3.1 s | 3 | development-only requirements set aside |
| `Netflix/dispatch@v20200702` | 3.1 s | 6 | development-only requirements set aside |
| `testdrivenio/django-on-docker@19554beaf1` | 3.3 s | 12 |  |
| `mdn/django-locallibrary-tutorial@02132ec8ed` | 3.3 s | 13 |  |
| `healthchecks/healthchecks@v1.19.0` | 3.7 s | 14 |  |
| `sahat/hackathon-starter@6.0.0` | 3.9 s | 3 |  |
| `testdrivenio/fastapi-tdd-docker@ec51c24ec3` | 4.3 s | 6 | development-only requirements set aside |
| `CTFd/CTFd@2.5.0` | 8.0 s | 9 |  |
| `MLH/mlh-hackathon-flask-starter` (default branch) | 9.1 s | 7 |  |
| `testdrivenio/flask-react-aws@aa77294b5d` | 12.2 s | 11 | development-only requirements set aside |
| `justdjango/django-ecommerce@260952e753` | 12.8 s | 19 |  |
| `wagtail/bakerydemo@7803f451d2` | 20.1 s | 41 | a cold scan of the repo reads 12 components; the committed example plans 7 of them (36 steps) |
| `rrebase/knboard` (default branch) | 25.0 s | 21 | development-only requirements set aside |
| `gothinkster/flask-realworld-example-app@4b95fb2227` | 29.9 s | 5 | cut short at the budget, says so; last-resort plan |
| `wger-project/wger@2.0` | 31.3 s | 14 | cut short at the budget, says so; last-resort plan; its own `django-recaptcha~=2.0.6` BLOCKS the steps from Django 4.0 |
| `testdrivenio/django-celery-project@c8d516ac6e` | 31.6 s | 13 | cut short at the budget, says so; last-resort plan |
| `taigaio/taiga-back@6.0.0` | 35.3 s | 2 | cut short at the budget, says so; no order found (out of budget) |
| `PostHog/posthog@1.10.0` | 37.5 s | 3 | cut short at the budget, says so; no order found (out of budget) |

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
