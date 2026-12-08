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
of the coverage measurement, the 6 holdout repos, justdjango/django-ecommerce, the MLH Flask starter, knboard, and greyli/bluelog, 18F/calc and cburmeister/flask-bones, one at a time. Timed Dec 2 evening on a shared 2-core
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


## Claim sweep

Does a deploy the plan puts no badge on actually start the app? `lockstep check owner/repo@ref`, as a judge runs it,
on 23 repos nobody tuned on before this run: none was used by the coverage measurement, the holdout, the crash sweep
or any review. They are what a judge finds first: GitHub's most-starred results for "flask app", "django tutorial" and
similar searches, apps and tutorials only (no libraries), 15–45 pins, each at its last commit before 2022-07-01 (so
from 2018–2022), 11 Flask and 12 Django ([the list](../proof/claim-sweep/repos.txt), [the
script](../scripts/claim_sweep.py), [per-repo results](../proof/claim-sweep/results.json)). The first 20 are the ones
every run since Dec 3 used; 3 more, found the same way, joined on Dec 8 (`CryceTruly/bookmarker-api`,
`Ceci-Aguilera/truck_signs_api`, `codingforentrepreneurs/REST-API`). The table below is the tenth run, as it went on
first contact (Dec 8, 08:02–10:14, on commit `9553318`): one repo at a time on a 2-core ARM64 VM shared with other
projects, each started only after two checks a minute apart found at least 3,000 MB available and a 1-minute load
under 3, and only with the runner's own conditions met (more than 3.5 GB available, load under 6, no other project's
headless browser); a repo the memory guard stopped wasn't retried. It found one false claim and a false failure, both
fixed the same day; those repos' re-runs are [below the table](#after-fixes-found-by-this-sweep), and from here the 23
are tuned on. It ran with 39 breaking releases in the graph; there are 51 since (Django 2.0, 2.1, 3.1, 4.1, 5.1, 6.0 and 6.1, five DRF releases,
Dec 8), so badges on today's code can be stricter: a re-check can flag deploys the sweep left unbadged. The sweep wasn't
run again for that. The nine runs before it, Dec 3 to 6, and what changed between them: [history](history.md#claim-sweep-earlier-runs).
Repos other people chose, all tuned on afterwards, are [reported apart](#repos-the-developer-didnt-choose-reported-apart).

For each deploy (a "replace or remove" deploy is a code change, counted apart):

- **No badge**: no BREAKING, MAJOR, TEST, UNVERIFIED or BLOCKED badge (LOCKSTEP alone is an order, not a risk): the
  plan's claim that the graph declares the deploy's pairs compatible and it crosses no breaking or major release.
  `check` calls it safe only where verify started the app (below). Every other deploy is **flagged**: its badge says test it, MAJOR included ("read the changelog":
  a major release can break what starting the app doesn't reach).
- **Safe**: no badge, and verify installed it, imported every package and started the project's own app there
  (Flask: its app or `create_app()`, and `db.create_all()` on SQLite; Django: the settings module its `manage.py` or
  deploy files name, or, when that one imports a package the requirements don't install, another of its settings
  modules; `django.setup()`, its urls, which import the views and models, Django's system checks as
  `manage.py check` runs them, and every app's template tags). Since Dec 8 (vitorfs/parsifal: "Safe" where a migration
  imports `django.utils.timezone.utc`, gone in Django 5.0), verify also imports every migration module and every module
  of the project's own apps (Flask: of its package), and the Safe: line says what ran; the tenth run is on that
  (and, after it, a module that needs an app not in INSTALLED_APPS is left out and named, as Django never imports it). `check` lists these under **Safe:**.
- **Unverified**: no badge, but verify couldn't start the app there, for a reason that isn't the plan's (below).
  `check` lists these under **Unverified:**, never as safe.
- **False claim**: a deploy with no badge that fails to install, import or start the app for a cause the plan
  brought, counted where that failure first appears. **Carried over**: the same failure, first seen at an earlier
  deploy that was flagged, still there at a later one with no badge (markdown 2.6.6 doesn't build on Python 3.12: the
  Python 3.12 deploy says TEST, and the WhiteNoise bump after it has no badge of its own; or the app's own code at a
  deploy flagged BREAKING, as `veryacademy/django-ecommerce-project`'s views import `force_text`, which Django 4.0
  removed, until that code changes). `check` lists these under **Carried over:**, naming the step where the failure
  first appears, and a false claim under **Fails:**.
- **MAJOR alone**: the deploys whose only badge is MAJOR ("read the changelog"). There, the app starts; or it
  **fails**: the app, or a package the deploy installs, fails to install, import or start, not the way the stack as
  it is already does (carried-over failures included); or it **wasn't checked**.

**Result (the tenth run, first contact, Dec 8; 22 of 23 repos, one stopped by the memory guard and re-run clean
below):** of 271 deploys, the plan put no badge on **55**. Verify started the app at **12** of them (**safe**), and
**1 failed for a cause the plan brought: 1 false claim**. The false claim: `hermanTenuki/ASCII-Generator.site` names
no Python, and the scan assumed 3.10, "the newest every pinned package runs on", reading only the packages in the
graph; opencv-python 4.4.0.44, not in the catalog, has Linux wheels for Python 3.6–3.8 only, so the first deploy
(certifi, NumPy, Pillow, psycopg2, pytz; no badge) fails to install it there. That deploy moved neither opencv-python
nor Python: the stack as it is fails the same way, but its install ran out of time here, so the sweep's rule can't
call it carried over (`check` listed it under Fails:, never Safe). The class: a Python assumed where a pin has wheels
for older Pythons only. Fixed in `1695b76`: such a pin caps the assumed Python (here 3.8). 14 fail the way an earlier
flagged deploy already did (carried over: `veryacademy/django-ecommerce-project` (5): its own code after its Django
4.0 deploy, flagged BREAKING (`force_text`); `hermanTenuki/ASCII-Generator.site` (2): opencv-python, after the false
claim's deploy; `codingforentrepreneurs/REST-API` (2): markdown 2.6.10, which doesn't build on Python 3.12 (`imp`),
first at its Python 3.12 deploy, flagged BREAKING and TEST; `Django-CRM/Django-CRM` (2): one where verify imported its
apps' admin modules, which need `django.contrib.admin`, not in its INSTALLED_APPS, so Django never imports them (`No
installed app with label 'admin'`), first at its Python 3.10 deploy, flagged BREAKING and TEST: a false failure of
verify's, fixed in `a9b902d`; the other drf-yasg 1.21.18 and up against its own `djangorestframework==3.12.4`, first
at a deploy flagged BLOCKED; `nickjj/docker-django-example` (1): its settings import `distutils`, gone in Python 3.12,
first at its Python 3.12 deploy, flagged BREAKING and TEST; `qzq1111/flask-restful-example` (1): python-docx 0.8.7
(`from collections import Sequence`) on Python 3.10, first at its Python 3.10 deploy, flagged BREAKING, MAJOR and
TEST, after a deploy that says to replace or remove it; `Vivify-Ideas/python-django-drf-boilerplate` (1): newrelic
6.4, which doesn't build on Python 3.12 (`distutils`), the same way). **28 are unverified**: Python 3.6 or 3.7, which
uv has no download of (for any platform) and this machine doesn't have (10): `codingforentrepreneurs/REST-API` (6),
`qzq1111/flask-restful-example`, `shyam999/Django-ecommerce`, `Django-CRM/Django-CRM`,
`antkahn/flask-api-starter-kit`; the stack as it is already fails or doesn't install the same way (2):
`practical-recommender-systems/moviegeek` (its boto3 and botocore pins conflict),
`Vivify-Ideas/python-django-drf-boilerplate` (its app, an `IsADirectoryError` in its settings); this machine can't
build or install a pin in time (10): `Ceci-Aguilera/truck_signs_api` (4, psycopg2-binary 2.8.6 and cffi 1.14.3, left
out), `liangliangyy/DjangoBlog` (3, mysqlclient, left out; its app then can't load MySQLdb),
`Vivify-Ideas/python-django-drf-boilerplate` (2, lxml 6.2.1), `apryor6/flask_api_example` (1, its installs took
longer than 240 s); the app didn't start for reasons of its own (6): `codingforentrepreneurs/REST-API` (3, its models'
foreign keys have no `on_delete`, which Django 2.0 made required: its Django 2.0 deploy says MAJOR only),
`Ceci-Aguilera/truck_signs_api` (2, its settings need a `DOCKER_SECRET_KEY` environment variable),
`stacklens/django_blog_tutorial` (1, it imports bootstrap4, which its requirements don't provide). The other **216 are
flagged**, mostly TEST: pins outside the graph or set aside, or a pair no release declares. At the 49 with a MAJOR
badge alone, the app started at 18, failed at 7 (`hermanTenuki/ASCII-Generator.site` (3): opencv-python, carried over
from the false claim's deploy; `veryacademy/django-ecommerce-project` (2): `force_text`, carried over from its Django
4.0 deploy; `qzq1111/flask-restful-example` (1): python-docx, carried over from its Python 3.10 deploy;
`Django-CRM/Django-CRM` (1): the admin modules, fixed since) and wasn't checked at 24. Starting the app isn't running
its tests: on a repo a reviewer chose (`feldroy/everycheese`, below), they ran the app's 24 tests and found
crispy-forms 2.0 breaking the login page at a MAJOR deploy, which is why MAJOR says to test (crispy-forms 2.0 is a
breaking release in the graph since Dec 8).

**The original 20 alone** (19 results; the 20th is the one the memory guard stopped): 220 deploys, 38 with no badge,
12 safe, 1 false claim (hermanTenuki's), 13 unverified, 12 carried over, 182 flagged. The ninth run had 16 safe on
the same 19: since then, two of those deploys are flagged BREAKING by changelog-sourced breaking releases
(`shyam999/Django-ecommerce`: django-crispy-forms 2.0; `antkahn/flask-api-starter-kit`: itsdangerous 2.1), one was
the module walk's false failure (`Django-CRM/Django-CRM`, fixed), one now runs on Python 3.10, where python-docx 0.8.7
fails (`qzq1111/flask-restful-example`: its plan moves Python 3.8 → 3.10 in one deploy, where the ninth run's went to
3.9 first; carried over), and one ran out of install time here (`apryor6/flask_api_example`); one safe deploy is new
(`miguelgrinberg/microblog-api`).

**A weaker level, tried and dropped.** Where verify can't start the app, it still records a weaker check of each
deploy: every pin installed and imported, and for Django the pinned apps in a minimal project with Django's system
checks (Flask: the imports alone). Shown for one run as "smoke-checked", it was measured where the app's own check ran
too: of 53 deploys where it passed, the app started at 40 and failed at 13, in the tenth run: 10 in the app's own code
using what the deploy removed (`distutils`, Python 3.12; `force_text` and `ugettext_lazy`, Django 4.0; `flask.ext`,
Flask 1.0) and 3 at Django-CRM's admin modules (the false failure, fixed since). In the ninth run, 9 of 54; in the
eighth, where it was dropped, 9 of 60. So it isn't shown as a verdict.

| Repo, at | App | `check` | Deploys | No badge | Safe | Unverified | False claims | Carried over | Flagged | MAJOR alone: app starts / fails / not checked |
|---|---|---|---|---|---|---|---|---|---|---|
| `miguelgrinberg/microblog-api@505fc1608d` | Flask | 85 s | 4 | 1 | 1 | 0 | 0 | 0 | 3 | 2 / 0 / 0 |
| `liangliangyy/DjangoBlog@f59d739de5` | Django | 166 s | 12 | 3 | 0 | 3 | 0 | 0 | 9 | 0 / 0 / 2 |
| `toddbirchard/flasklogin-tutorial@bb3141d200` | Flask | 133 s | 2 (+1 code) | 0 | 0 | 0 | 0 | 0 | 2 | 1 / 0 / 0 |
| `nickjj/docker-django-example@b87f4654da` | Django | 124 s | 13 | 8 | 7 | 0 | 0 | 1 | 5 | 3 / 0 / 0 |
| `hackersandslackers/flask-blueprint-tutorial@d7d2e5a7b0` | Flask | stopped | stopped about 80 s in by the runner's memory guard (under 2,000 MB available); not retried; re-run below | | | | | | | |
| `stacklens/django_blog_tutorial@5e9579037e` | Django | 386 s | 13 | 1 | 0 | 1 | 0 | 0 | 12 | 0 / 0 / 0 |
| `JackStouffer/Flask-Foundation@8504bb5c50` | Flask | 30 s | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 / 0 / 1 |
| `practical-recommender-systems/moviegeek@e945305e03` | Django | 351 s | 17 | 1 | 0 | 1 | 0 | 0 | 16 | 0 / 0 / 0 |
| `antkahn/flask-api-starter-kit@4a9bcbb37c` | Flask | 359 s | 8 (+1 code) | 2 | 1 | 1 | 0 | 0 | 6 | 0 / 0 / 0 |
| `veryacademy/django-ecommerce-project@85d194eab6` | Django | 334 s | 18 | 6 | 1 | 0 | 0 | 5 | 12 | 6 / 2 / 0 |
| `apryor6/flask_api_example@25bc34a38f` | Flask | 620 s | 7 (+1 code) | 1 | 0 | 1 | 0 | 0 | 6 | 0 / 0 / 1 |
| `hermanTenuki/ASCII-Generator.site@92f0149041` | Django | 359 s | 17 | 3 | 0 | 0 | 1: step 1: opencv-python 4.4.0.44 doesn't build: no wheel for Python 3.10 on any platform; its wheels are for Python 3.6–3.8 | 2 | 14 | 0 / 3 / 0 |
| `miguelgrinberg/two-factor-auth-flask@462d64a1a6` | Flask | 56 s | 10 | 0 | 0 | 0 | 0 | 0 | 10 | 0 / 0 / 3 |
| `cfpb/consumerfinance.gov@483a5a9404` | Django | 296 s | 36 | 0 | 0 | 0 | 0 | 0 | 36 | 0 / 0 / 1 |
| `qzq1111/flask-restful-example@7e61b15eb7` | Flask | 345 s | 11 (+1 code) | 2 | 0 | 1 | 0 | 1 | 9 | 0 / 1 / 2 |
| `shyam999/Django-ecommerce@7bb9687cc1` | Django | 93 s | 13 | 1 | 0 | 1 | 0 | 0 | 12 | 1 / 0 / 0 |
| `nuvic/flask_for_startups@cddd828b75` | Flask | 107 s | 5 (+1 code) | 2 | 2 | 0 | 0 | 0 | 3 | 1 / 0 / 0 |
| `Django-CRM/Django-CRM@52d972be3e` | Django | 206 s | 13 (+1 code) | 3 | 0 | 1 | 0 | 2 | 10 | 0 / 1 / 0 |
| `MaxHalford/flask-boilerplate@a170e7cec6` | Flask | 103 s | 7 | 0 | 0 | 0 | 0 | 0 | 7 | 0 / 0 / 3 |
| `Vivify-Ideas/python-django-drf-boilerplate@9313481a56` | Django | 211 s | 12 | 4 | 0 | 3 | 0 | 1 | 8 | 0 / 0 / 1 |
| `CryceTruly/bookmarker-api@0cd8946a97` | Flask | 100 s | 7 | 0 | 0 | 0 | 0 | 0 | 7 | 4 / 0 / 0 |
| `Ceci-Aguilera/truck_signs_api@8d29bbf08b` | Django | 242 s | 20 | 6 | 0 | 6 | 0 | 0 | 14 | 0 / 0 / 4 |
| `codingforentrepreneurs/REST-API@b5e4afe61a` | Django | 107 s | 24 (+1 code) | 11 | 0 | 9 | 0 | 2 | 13 | 0 / 0 / 6 |
| **Total** | | | 271 (+7 code) | 55 | 12 | 28 | 1 | 14 | 216 | 18 / 7 / 24 |
| **The original 20 alone** (19 results) | | | 220 (+6 code) | 38 | 12 | 13 | 1 | 12 | 182 | 14 / 7 / 14 |

### After fixes found by this sweep

Two fixes came out of the first contact, each with a test, the six example plans byte-identical and CI green:
`1695b76` (a pin whose wheels are all for one CPython version each, none pure-Python or abi3, caps the Python the scan
assumes: opencv-python 4.4.0.44 → Python 3.8) and `a9b902d` (verify's import of every module of the project's own
apps leaves out, and names, a module that needs an app not in INSTALLED_APPS, as Django does: "not imported:
common.admin: needs app admin, not in INSTALLED_APPS"; across this run's 22 results, every round, that was the only
failure the module import alone produced). Scanned again with both, only `hermanTenuki/ASCII-Generator.site`'s stack
changed (Python 3.10 → 3.8). That repo, `Django-CRM/Django-CRM` and the one the memory guard stopped were checked
again on `a9b902d`, the same way, with a 1-second memory sampler: no guard stop; the runner's process tree (the check
and what it starts) peaked at 764 MB, and the machine kept at least 3,031 MB available. On first contact, `hackersandslackers/flask-blueprint-tutorial`
started with 3,881 MB available and its re-run peaked at 751 MB, so most of what tripped the guard then (under
2,000 MB) was likely outside this check; no sampler was running then to say. These rows and totals are after fixes
found by this sweep, so not first contact; the headline numbers are the table above.

- **hermanTenuki**: with Python 3.8 assumed, the stack as it is installs (opencv-python is left out here only: PyPI
  has x86_64 wheels, none for this ARM machine), and its first deploy, with no badge, is unverified for that. Its
  Python 3.8 → 3.9 deploy says TEST, naming "opencv-python 4.4.0.44 has no Linux wheel for Python 3.9", and fails
  there; the MAJOR deploy after it fails the same way.
- **Django-CRM**: `check -v` names its 7 apps' admin modules as not imported, and its django-storages 1.13 deploy is
  safe again, as in the ninth run.
- **hackersandslackers**: 81 s, 3 deploys, all flagged; at its 2 MAJOR deploys the app starts.

| Repo, at | App | `check` | Deploys | No badge | Safe | Unverified | False claims | Carried over | Flagged | MAJOR alone: app starts / fails / not checked |
|---|---|---|---|---|---|---|---|---|---|---|
| `hermanTenuki/ASCII-Generator.site@92f0149041` | Django | 223 s | 15 | 1 | 0 | 1 | 0 | 0 | 14 | 0 / 1 / 2 |
| `Django-CRM/Django-CRM@52d972be3e` | Django | 208 s | 13 (+1 code) | 3 | 1 | 1 | 0 | 1 | 10 | 1 / 0 / 0 |
| `hackersandslackers/flask-blueprint-tutorial@d7d2e5a7b0` | Flask | 81 s | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 2 / 0 / 0 |
| **Total** | | | 31 (+1 code) | 4 | 1 | 2 | 0 | 1 | 27 | 3 / 1 / 2 |
| **All 23, after fixes** (these 3 rows in place) | | | 272 (+7 code) | 53 | 13 | 29 | 0 | 11 | 219 | 21 / 4 / 26 |
| **The original 20, after fixes** | | | 221 (+6 code) | 36 | 13 | 14 | 0 | 9 | 185 | 17 / 4 / 16 |

### Repos the developer didn't choose, reported apart

Four repos other people picked, on Dec 4, came first, and each found something the 20 didn't. On three of them a
deploy with no badge broke the app:

- `babybuddy/babybuddy@v1.5.0`: Django 4.0 → 4.1. django-import-export 2.4, set aside by the plan, declares Django up
  to 3.1 and fails Django's admin checks on 4.1, and easy-thumbnails 2.8.1, raised by the plan at an earlier deploy,
  declares up to 4.0. Neither was checked once the plan had set it aside or raised it, and verify never set the
  project up (its `manage.py` names no settings module; its docker-compose file does).
- `alerta/alerta@v8.0.0`: the Flask 2.0 deploy left Werkzeug unpinned (3.0.6, which Flask 2.0 fails with), and the
  Python 3.8 deploy moved PyJWT 1.7 to 2.9, past the `ExpiredSignature` it imports, only because 1.7's classifiers
  stop at 3.7.
- `flaskbb/flaskbb@354bebc`: SQLAlchemy 1.3 → 1.4. SQLAlchemy-Utils 0.36.8, which asks only for `SQLAlchemy>=1.0`
  and came out before 1.4, fails on it. `check` had also dropped `-e .`, the project itself, which flaskbb's plugins
  require, so its pins didn't resolve and verify checked nothing.

On `TabbycatDebate/tabbycat@0a3fe08ae` the 30 s search ran out, and the fallback plan moved Django alone, every step
TEST; and its "Today" line blamed the stack for this machine's limits (an optional module of django-extensions,
psycopg2 not building). All fixed since (see [How Lockstep plans](planner.md)); the four repos are tuned on now, so
they are not in the totals above. Two more, chosen by another reviewer on Dec 5, joined them: `feldroy/everycheese`
(Django 3.1; base, local and production requirements files) and `spiral-project/ihatemoney` (Flask 1.1, its pins in
`setup.cfg`), first measured before any change they led to ([the fifth run's
rows](../proof/claim-sweep/results-outside-fifth-run.json)); the sixth and seventh runs came after those changes, so
all six are tuned on now. Counted as above, **from the seventh run** (Dec 5, code `853155c`; [the sixth run's
rows](../proof/claim-sweep/results-outside-sixth-run.json)). The eighth run, on Dec 6's code, did the 20 above and
then stopped at the first of these six: this machine, shared with other projects, ran short of memory twice during
babybuddy's check; the ninth did the 20 alone, and the tenth the 23 and a reviewer's two (below). So these six
are not on Dec 6's changes or later ones:

| Repo, at | App | `check` | Deploys | No badge | Safe | Unverified | False claims | Carried over | Flagged | MAJOR alone: app starts / fails / not checked |
|---|---|---|---|---|---|---|---|---|---|---|
| `babybuddy/babybuddy@v1.5.0` | Django | 607 s | 18 | 5 | 1 | 3 | 0 | 1 | 13 | 2 / 0 / 1 |
| `alerta/alerta@v8.0.0` | Flask | 184 s | 7 | 2 | 0 | 0 | 0 | 2 | 5 | 0 / 0 / 2 |
| `flaskbb/flaskbb@354bebc` | Flask | 265 s | 10 (+1 code) | 1 | 1 | 0 | 0 | 0 | 9 | 2 / 0 / 0 |
| `TabbycatDebate/tabbycat@0a3fe08ae` | Django | 559 s | 17 (+1 code) | 2 | 1 | 0 | 0 | 1 | 15 | 3 / 2 / 0 |
| `feldroy/everycheese@4ecd09fb0a` | Django | 487 s | 15 | 1 | 0 | 1 | 0 | 0 | 14 | 3 / 0 / 1 |
| `spiral-project/ihatemoney@f389c56259` | Flask | 31 s | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 / 0 / 1 |
| **Total** | | | 69 (+2 code) | 11 | 3 | 4 | 0 | 4 | 58 | 10 / 2 / 5 |

- **babybuddy**: this run set django-filter aside too (18 deploys; 19 in the fifth run). Its Django deploys, 3.2 to
  5.2, say TEST (set-aside pins, and easy-thumbnails, outside the graph). verify sets the project up with
  `babybuddy.settings.base` (from `docker-compose.example.sqlite.yml`): the app starts at the first 5 deploys. From
  Django 4.0 until Python 3.10 it can't be checked here (a pin needs lxml 6.2.1, which has no ARM wheel for Python 3.8
  and doesn't build here); at the Python 3.10 deploy (BREAKING, TEST), the first after them, `django.setup()` fails
  with a `TypeError` (`check`'s Fix line points at django-import-export, which the plan set aside). In the seventh
  run the check's 10-minute limit ran out 2 deploys later than in the sixth: the deploy with no badge after Python
  3.10 fails the same way (carried over), and the Django 5.0 deploy (BREAKING, TEST) fails on
  `django.utils.datetime_safe`, which Django 5.0 removed (django-import-export again); the 4 deploys after it weren't
  checked. So of its 5 deploys with no badge, 1 is safe, 1 carried over, and 3 unverified, 2 for lxml and 1 for the
  time limit (the sixth run: 4 unverified, 2 for the time limit).
- **alerta**: the stack as it is already fails today (Flask 1.1.2 with Werkzeug 3: flask-compress and flask-cors
  can't import), so its first 2 deploys aren't the plan's. The Flask 2.0 deploy (BREAKING, TEST) pins
  `werkzeug==2.3.8` and imports; PyJWT stays on 1.7, and the Python 3.9 deploy says TEST for it. From the Flask 2.0
  deploy on, the app's import stops at `from jwt.algorithms import RSAAlgorithm`: PyJWT 1.7 defines it only when
  cryptography imports, and alerta's cryptography 2.9.2 doesn't build on this machine. Its 2 app fails are that,
  carried to 2 deploys with no badge: this machine's limit, counted as app fails all the same.
- **flaskbb**: `-e .` resolves, and the app starts at the first 6 deploys, SQLAlchemy 1.4 among them (BREAKING
  and TEST; verify raises SQLAlchemy-Utils to 0.42.1). Flask 2.2 (BREAKING, in lockstep) fails in flaskbb's own code
  (`flask._compat`), and the last 3 deploys are BLOCKED by flaskbb's own `setup.py` (`idna<3`).
- **tabbycat**: `check` searched again for 180 s and planned the bridges first (DRF 3.15.1 and Channels 3.0.5
  before Django 4.0); the app starts at the 4 deploys before Django 4.0. Verify's first round found its Django 4.0
  deploy (BREAKING, TEST) failing: django-dynamic-preferences 1.10.1, outside the graph, passes Django's signals a
  `providing_args` argument, which Django 4.0 removed, and r-django-jet imports `ugettext_lazy`, gone too. In the
  sixth run that was the answer: the first round took 301 s, and another as long wouldn't have fit the 10-minute
  limit. In the seventh, on a quieter machine, it was quicker, so a second round ran with the first one's fixes: a new
  deploy before Django 4.0 says to replace or remove r-django-jet (a code change), django-dynamic-preferences is raised
  to 1.16.0 at Django 4.0, and django-polymorphic to 4.11.7 at Python 3.12 (MAJOR there). Django 4.0 still fails, now
  on django-polymorphic 3.0 (`force_text`) and django-summernote's `url`. Either way, every deploy from Django 4.0 on
  fails: the ones with no badge count as carried over, and the 2 with a MAJOR badge alone as failing. So the plan
  `check` prints for tabbycat depends on how fast the machine is ([why](planner.md#time-budget)); `lockstep plan`
  doesn't. Its Node.js 24 deploy says TEST in the seventh run: webpack 4.43.0, which only its lock file pins, fails on
  Node.js 17 and later (4.47.0 runs on 18 and later).
- **everycheese**: verify loaded `config.settings.local`, which imports debug_toolbar, a development-only pin the
  plan set aside, and said "your current stack already fails", which was false and hid the real breaks: its 2 deploys
  with no badge, and every other, went unverified. The check took 672 s, over its 10-minute limit, and a second run
  planned 17 deploys where the first planned 15 (the search's budget was wall-clock seconds on a busy machine). Since:
  a module the requirements don't install is "not checked", never the stack's failure, and verify tries the project's
  other settings modules; with `config.settings.test` the app starts at the first 5 deploys, and fails at the Django
  4.0 deploy (BREAKING, TEST), where verify raised django-allauth 0.42 (which breaks on Django 4.0) to 0.63.6, which
  wants its AccountMiddleware in `settings.MIDDLEWARE`: a configuration error where the deploy before started the app
  is now that deploy's failure; its one deploy with no badge, after that one, is unverified, since the app's start
  still stops there. The search budget counts work now, not seconds, so the plan doesn't depend on how busy the
  machine is: 15 deploys, with django-crispy-forms set aside, and the check took 7 min 45 s on its own, 8 min 12 s in
  the sixth run and 8 min 7 s in the seventh.
- **ihatemoney**: verify found no Flask app (`ihatemoney/wsgi.py`, inside the package, which its entrypoint script's
  gunicorn line names after its options), and its Python 3.12 deploy failed on MarkupSafe 3, which the plan left
  floating although the curated breaking releases list MarkupSafe 2.1 (`soft_unicode`, which its Jinja2 2.11 imports).
  Since: verify finds `ihatemoney.wsgi`, and each deploy caps a floating dependency below a curated breaking release
  one of its requirers predates (MarkupSafe 2.0.1, SQLAlchemy 1.3.24 under Flask-SQLAlchemy 2.4): the Python 3.12
  deploy installs and imports, and the app's start stops at an exchange-rate lookup (`KeyError: 'rates'`), not
  checked. The reviewer also ran its 69 tests: 6 fail at the first deploy, Flask-WTF 1.1 (MAJOR) with WTForms 2.2.

### A reviewer's two repos (Dec 8), reported apart

A reviewer chose and checked two more on Dec 8 ([the list](../proof/claim-sweep/reviewer-repos.txt)), and each led to a
change before the tenth run: `vitorfs/parsifal` (Django 3.2), where "Safe" stood at deploys whose migrations fail
on Django 5.0 and django-crispy-forms 2.0 was badged MAJOR only, and `briancappello/flask-react-spa` (Flask 1.1, 59
pinned packages), where no Python was planned (its Dockerfile's `python:alpine3.6` names none, and no Python runs
every pin) and Werkzeug 1.0 was badged MAJOR only. Tuned on since (every migration and every module of the project's
own apps imported, a Python assumed by the documented rule, 13 breaking releases from changelogs, a failure recorded
on the release a fix moves), so they are never in the totals above. Counted the same way, in the tenth run, right after
the 23 ([rows](../proof/claim-sweep/results-reviewer.json)):

| Repo, at | App | `check` | Deploys | No badge | Safe | Unverified | False claims | Carried over | Flagged | MAJOR alone: app starts / fails / not checked |
|---|---|---|---|---|---|---|---|---|---|---|
| `vitorfs/parsifal@54180ba6c8` | Django | 223 s | 14 | 5 | 2 | 0 | 0 | 3 | 9 | 3 / 0 / 0 |
| `briancappello/flask-react-spa@b9e4c4b6b2` | Flask | 676 s | 12 | 2 | 0 | 2 | 0 | 0 | 10 | 0 / 0 / 1 |
| **Total** | | | 26 (+0 code) | 7 | 2 | 2 | 0 | 3 | 19 | 3 / 0 / 1 |

- **parsifal**: Django 4.0 and django-crispy-forms 2.0 are BREAKING deploys now, and verify's second round moved
  django-compressor 2.4 → 4.4 into its second deploy, ahead of Django 4.0 (2.4's template tags fail on 4.0,
  `force_text`). The app starts at its Django 4.1 and
  4.2 deploys (safe). Its Django 5.0 deploy (BREAKING) fails at its migrations (`django.utils.timezone.utc`), and the
  3 deploys with no badge after it fail the same way (carried over).
- **flask-react-spa**: Python 3.8 assumed ("the newest of those the most pinned packages run on (41 of 42)"; filelock
  3 runs on 3.10 and later). Planning took most of `check`'s 10 minutes, so verify ran out of time before installing
  any deploy, the stack as it is included: its 2 deploys with no badge are unverified. Its Werkzeug 1.0 deploy says
  BREAKING, and its last 5 are BLOCKED by its own `kombu==4.6.7` (from the 9th, with `celery==4.4.7`).

## Crash sweep

`lockstep check owner/repo@ref` exactly as a judge runs it (default 30 s plan budget, 10 min limit, a 15 min guard
around each run), on 30 public Django, Flask and FastAPI apps, a few with a Node frontend, that played no part in tuning
Lockstep. Each repo is pinned to its last commit before 2021-07-01 (or a release tag from 2020–21), so the apps are from
2017–2021. Run on Dec 3, one at a time, on a 2-core ARM64 VM shared with other projects (load 2 to 15).

**No crash, no hang**: 28 runs ended with a plan and a verify summary, 2 with "nothing the graph covers" (exit 2). A
first pass found what this one doesn't: a reporting bug that showed "0 of 15 checked" after a round cut by the time
limit, install timeouts reported as failures of the app, build failures that are this machine's (lxml without libxml2
headers, an archive uv can't unpack), old sdists that need an older setuptools to build (django-allauth 0.41–0.43,
retried with `setuptools<60` as a build constraint and said so), and two Flask apps that ended with "no complete plan"
because of Flask-Script. Each is fixed; the table is the second pass, on the final code.

| Repo, at | App | `check` time | Plan | Verify (each planned step installed and imported) |
|---|---|---|---|---|
| `DjangoGirls/djangogirls@22f1d8093f` | Django | 11 min 09 s | 15 deploys (5 BREAKING, 2 MAJOR, 12 TEST) | 0 of 15 steps fully checked; 4 fail; 11 not checked here |
| `HackSoftware/Django-Styleguide-Example@8cf45e9fc5` | Django | 2 min 03 s | 16 deploys (5 MAJOR, 2 LOCKSTEP, 4 BREAKING, 2 TEST) | 0 of 16 steps fully checked; 13 partly checked; 3 not checked here |
| `vintasoftware/django-react-boilerplate@12a3d7a457` | Django + React | 0 min 25 s | 4 deploys (2 MAJOR, 1 UNVERIFIED, 2 BREAKING) | not run: the scan found no Python packages to install, and verify doesn't install or check npm packages |
| `netbox-community/netbox@v2.10.0` | Django | 9 min 03 s | 11 deploys (4 BREAKING, 2 MAJOR, 8 TEST) | 0 of 15 steps fully checked; 2 fail; 13 fail only as today's stack does; caps: markupsafe<2.0 |
| `saleor/saleor@2.10.0` | Django + Node | 2 min 34 s | 12 deploys (9 TEST, 3 BREAKING) | 0 of 12 steps fully checked; 5 fail; 7 not checked here |
| `django/djangoproject.com@96f48e25ed` | Django | 0 min 13 s | 16 deploys (16 BLOCKED, 3 MAJOR, 11 TEST, 5 BREAKING) | 0 of 16 steps fully checked; 15 fail; 1 not checked here |
| `mdn/kuma@c705739a25` | Django + Node | 8 min 10 s | 14 deploys (1 UNVERIFIED, 4 BREAKING, 9 TEST) | 0 of 14 steps fully checked; 9 fail; 5 fail only as today's stack does |
| `mozilla/bedrock@c25b194afd` | Django + Node | 1 min 29 s | 29 deploys (12 MAJOR, 1 UNVERIFIED, 25 BLOCKED, 7 BREAKING, 12 TEST, 1 LOCKSTEP) | 0 of 29 steps fully checked; 16 fail; 13 not checked here |
| `readthedocs/readthedocs.org@6.0.0` | Django + Node | 7 min 12 s | 15 deploys (4 BREAKING, 10 TEST) | 0 of 15 steps fully checked; 10 fail only as today's stack does; 5 not checked here |
| `pretix/pretix@v3.14.0` | Django | 1 min 29 s | 12 deploys (1 UNVERIFIED, 4 BREAKING, 2 MAJOR, 9 TEST) | 0 of 12 steps fully checked; 4 fail; 8 fail only as today's stack does |
| `ArchiveBox/ArchiveBox@v0.6.2` | Django + Node | 0 min 13 s | 3 deploys (1 BREAKING) | not run: the scan found no Python packages to install, and verify doesn't install or check npm packages |
| `gtalarico/django-vue-template@1106978b4c` | Django + Vue | 3 min 15 s | 12 deploys (11 TEST, 4 BREAKING, 1 LOCKSTEP, 1 MAJOR) | 11 of 16 steps fully checked; 5 not checked here |
| `wsvincent/djangox@8e05085caf` | Django | 1 min 39 s | 16 deploys (5 MAJOR, 3 BREAKING, 2 TEST) | 1 of 16 steps fully checked; 15 partly checked |
| `LondonAppDeveloper/recipe-app-api@4ce5743c56` | Django REST | 0 min 56 s | 20 deploys (3 MAJOR, 1 UNVERIFIED, 6 BREAKING) | 0 of 20 steps fully checked; 12 partly checked; 8 not checked here |
| `sibtc/django-multiple-user-types-example@c1aaa062d9` | Django | 0 min 37 s | 16 deploys (5 BREAKING, 1 MAJOR, 1 LOCKSTEP) | 9 of 16 steps fully checked; 7 not checked here |
| `codingforentrepreneurs/Try-Django@a46ab93027` | Django | 0 min 08 s | nothing the graph covers (no pins it knows) |  |
| `miguelgrinberg/flasky@4459abeb95` | Flask | 0 min 04 s | nothing the graph covers (no pins it knows) |  |
| `hack4impact/flask-base@f77172ab47` | Flask | 1 min 38 s | 19 deploys (12 MAJOR, 4 TEST, 1 to replace or remove, 2 LOCKSTEP, 4 BREAKING) | 0 of 19 steps fully checked; 7 fail; 12 not checked here |
| `mjhea0/flaskr-tdd@d28112ce73` | Flask | 0 min 47 s | 3 deploys (2 MAJOR, 1 LOCKSTEP, 2 BREAKING) | 2 of 3 steps fully checked; 1 fail only as today's stack does; caps: jinja2<3.1, itsdangerous<2.1, werkzeug<2.0 |
| `lingthio/Flask-User-starter-app@9d97fc2b72` | Flask | 3 min 30 s | 11 deploys (1 UNVERIFIED, 1 BLOCKED, 5 MAJOR, 2 TEST, 3 LOCKSTEP, 1 to replace or remove, 4 BREAKING) | 0 of 13 steps fully checked; 4 partly checked; 9 not checked here |
| `greyli/todoism@55f223fa63` | Flask | 1 min 10 s | 7 deploys (5 MAJOR, 1 LOCKSTEP, 3 BREAKING, 2 TEST) | 7 of 7 steps fully checked |
| `greyli/catchat@6090e7e8d1` | Flask | 2 min 00 s | 9 deploys (1 UNVERIFIED, 1 to replace or remove, 4 BLOCKED, 4 MAJOR, 1 LOCKSTEP, 2 BREAKING, 1 TEST) | 0 of 9 steps fully checked; 5 fail; 4 fail only as today's stack does |
| `frol/flask-restplus-server-example@fa5a2cdbc1` | Flask | 1 min 33 s | 2 deploys (1 UNVERIFIED, 1 MAJOR, 1 TEST) | 0 of 2 steps fully checked; 2 fail only as today's stack does; caps: markupsafe<2.0 |
| `testdrivenio/flask-vue-crud@624f89f7f5` | Flask + Vue | 0 min 35 s | 5 deploys (3 MAJOR, 3 BREAKING) | 0 of 5 steps fully checked; 4 fail; 1 fail only as today's stack does; caps: jinja2<3.1, itsdangerous<2.1, werkzeug<2.0 |
| `nickjj/build-a-saas-app-with-flask@7283cbadd1` | Flask + Node | 1 min 18 s | 10 deploys (3 MAJOR, 4 BREAKING, 1 LOCKSTEP, 1 TEST) | 10 of 10 steps fully checked; caps: jinja2<3.1, wtforms<3.0, itsdangerous<2.1 |
| `realpython/flask-boilerplate@488e33624b` | Flask | 0 min 19 s | 2 deploys (2 MAJOR, 1 UNVERIFIED) | 0 of 2 steps fully checked; 2 fail |
| `tiangolo/full-stack-fastapi-postgresql@0.5.0` | FastAPI + Vue | 1 min 24 s | 11 deploys (1 UNVERIFIED, 5 MAJOR, 2 BREAKING, 2 TEST) | 3 of 11 steps fully checked; 8 not checked here |
| `Buuntu/fastapi-react@0e62a8e771` | FastAPI + React | 1 min 04 s | 7 deploys (3 MAJOR, 2 BREAKING, 1 TEST) | 0 of 7 steps fully checked; 7 partly checked; caps: markupsafe<2.1 |
| `rednafi/fastapi-nano@f4cdcb3509` | FastAPI | 0 min 45 s | 2 deploys (1 BREAKING, 1 TEST) | 2 of 2 steps fully checked |
| `Kludex/fastapi-microservices@2455cca67d` | FastAPI | 0 min 31 s | 2 deploys (1 BREAKING, 1 TEST) | 1 of 2 steps fully checked; 1 partly checked; caps: aioredis<2.0 |

How to read the verify column: *fully checked* steps installed and imported every pinned package (and, for Django, each
app's models, urls and views); *partly checked* left out modules that need a configured app or packages this machine
can't build; *fail only as today's stack does* means the app as it is already fails that way; *caps* are unpinned
dependencies that moved on and break the app today, with the cap that fixes it. Much of *not checked here* is this
machine: it has no Python 3.6 or 3.7 (and uv has no download of them for any platform), and there is no `pg_config` or
libxml2 to build psycopg2 or lxml from source. On a machine with those, more steps are checked.

### The second crash sweep (Dec 7)

`lockstep check` on 32 more repos nobody tuned on, chosen and committed before the run
([the list](../proof/crash-sweep/repos.txt)): Django, Flask and FastAPI apps, 9 at their last commit before
2021-07-01, 14 at their last before 2023-07-01, and 9 at their HEAD on Dec 7. One at a time, on the same 2-core ARM64 VM, with the runner's memory guard (a check is stopped when the machine has under
2,000 MB available, and not run again), then 5 re-runs. Every run, with the commit whose code it ran, its time,
outcome and peak memory (the check's whole process tree, sampled every 2 s from the seventh run on):
[results.json](../proof/crash-sweep/results.json), made by `scripts/crash_sweep_results.py`.

**No crash, no traceback and no false claim in 37 runs.** Of the 32 first runs, 24 ended with a plan, 3 with
"nothing the graph covers" (no dependency files, or nothing pinned), 1 with a one-line refusal, and 4 were stopped
by the memory guard. Both of those were fixed during the sweep, and the repos run again:

- The refusal: `gothinkster/django-realworld-example-app` (2017) pins only versions older than the graph, and check
  stopped with "no components the graph covers". Planned now, as when only some are older: 18 deploys.
- The four memory stops were Lockstep's own process, not the machine's other work: the planner's cache of each stack
  state's undeclared pairs kept up to 300,000 states, keyed by all their (product, release) pairs, and every set-aside
  trial planner kept its own. Keyed by release names and emptied after each search, it gives the same plans (the six
  example plans byte for byte), and the four re-runs peaked at 861 to 1,117 MB, where the first runs had been stopped
  at 1,833 to 1,873 MB.

Two more changes came from the HEAD repos: a stack with nothing to move says what was checked and why verify didn't
run, and a package newer than the graph (mealie's openai 3.62.2) is left as it is, its partners' steps flagged
UNVERIFIED, instead of refusing the plan. The runs used five commits' code: cf42f73 (2 runs), 2c7c4c6 (16), 4914130
(10), 9b7196e (2) and dd747a2 (7, the re-runs among them). After the memory fix, no run peaked above 1,117 MB. Two
runs reached check's 10-minute limit and said which steps it left unchecked; redash's took 843 s in all, its planning
(54 components) most of it. Its `Limit:` line read "stopped at the 10 min limit"; the limit stops new installs, not
planning, and the line now says when planning alone passed it ("scanning and planning took 12.6 min, past the 10 min
limit ..., so no step was installed").

Coverage, measured on 12 real repos and 6 it wasn't tuned on (several of them above):
[How much of what real repos pin can Lockstep check?](coverage.md)

Scanning a repo you know, leave out what you don't want planned with `--exclude a,b` or a `lockstep.yml` (`exclude:`,
`components:`, `name:`; see the README's "Tuning a scan"), and run `lockstep check <repo>` to install and import each
step as well.

What the scanner can't use, it names in one line instead of guessing: a range or an unpinned package (a committed
`poetry.lock`, `Pipfile.lock`, `package-lock.json` or `yarn.lock` settles it), an image or a base OS outside the
catalog, and other ecosystems. `neo4j/neo4j-java-driver@5.0` gives *"bundle/pom.xml: Java (Maven) is outside the
catalog … not read"* and saves nothing. A repo that doesn't exist is one line too; past GitHub's rate limit, the files come from the repository's archive.

Query the same store with Cypher, from Python (`lockstep query`) or with the Relate CLI:

```bash
sh scripts/install_relate_cli.sh                        # the relate CLI v1.5.0, sha256 checked, to ~/.local/bin
relate -d data/store --read-only "
  MATCH (t:Release {name:'django-5.2'})-[req:REQUIRES]->(p:Product)<-[:RELEASE_OF]-(cur:Release)<-[:USES]-(:Stack {name:'priya-shop'})
  WHERE NOT (t)-[:COMPATIBLE_WITH]->(cur)
  MATCH (os:Release)-[:SHIPS]->(ok:Release)<-[:COMPATIBLE_WITH]-(t)
  WHERE ok.product = p.name AND os.product = 'ubuntu'
  WITH p, cur, req, os ORDER BY os.released
  RETURN p.name AS blocked_on, cur.cycle AS you_run, req.spec AS needs, collect(os.name)[0] AS first_ubuntu_that_ships_it"
```
