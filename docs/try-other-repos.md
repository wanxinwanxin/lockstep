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
on 20 repos nobody tuned on (nine runs; the table is the last, on the code of Dec 6 evening, commit `532079f`, with
one repo checked again on `0cb8c8b`, below the table): none was used before by the coverage measurement, the holdout,
the crash sweep or any review. They are what a judge finds first: GitHub's most-starred results for "flask app",
"django tutorial" and similar searches, apps and tutorials only (no libraries), 15–45 pins, each at its last commit
before 2022-07-01 (so from 2018–2022), 10 Flask and 10 Django ([the list](../proof/claim-sweep/repos.txt), [the
script](../scripts/claim_sweep.py), [per-repo results](../proof/claim-sweep/results.json), [eighth
run](../proof/claim-sweep/results-eighth-run.json), [seventh run](../proof/claim-sweep/results-seventh-run.json),
[sixth run](../proof/claim-sweep/results-sixth-run.json), [fifth run](../proof/claim-sweep/results-fifth-run.json),
[fourth run](../proof/claim-sweep/results-fourth-run.json), [third run](../proof/claim-sweep/results-third-run.json),
[first run](../proof/claim-sweep/results-first-run.json)). Run on Dec 3 to 6, one at a time, on a 2-core ARM64 VM
shared with other projects; in the last six runs each repo started only with more than 3.5 GB of memory available (3
GB in the earlier runs), and in the last four, only with the 1-minute load under 6 and no other project's headless
browser running. "0 false claims" is about these 20 repos only. Six repos other people chose, all of which Lockstep
was tuned on afterwards, are [reported apart](#repos-the-developer-didnt-choose-reported-apart). The last four runs
are on the fixes of Dec 5 (verify's settings and Flask app discovery, configuration errors a deploy brings, caps below
curated breaking releases, and a search budget that counts work); the last three also on the evening's (a repo that
names no Python starts from the newest one out by its commit's date, a requirement whose name starts with "http" is no
longer skipped as a URL, a known Node.js break of an npm package only the lock file pins flags the Node.js deploy, and
webpack 4.47.0 for Node.js 18 and later); the last two also on Dec 6's, and the last on Dec 6 evening's (a development
tool the app loads is planned, not set aside; a package installed from the project's own folder that imports the app
is checked with the app; a pair uv blocks is recorded and planned around before installing; below the table).

For each deploy (a "replace or remove" deploy is a code change, counted apart):

- **No badge**: no BREAKING, MAJOR, TEST, UNVERIFIED or BLOCKED badge (LOCKSTEP alone is an order, not a risk): the
  plan's claim that the graph declares the deploy's pairs compatible and it crosses no breaking or major release.
  `check` calls it safe only where verify started the app (below). Every other deploy is **flagged**: its badge says test it, MAJOR included ("read the changelog":
  a major release can break what starting the app doesn't reach).
- **Safe**: no badge, and verify installed it, imported every package and started the project's own app there
  (Flask: its app or `create_app()`, and `db.create_all()` on SQLite; Django: the settings module its `manage.py` or
  deploy files name, or, when that one imports a package the requirements don't install, another of its settings
  modules; `django.setup()`, its urls, which import the views and models, Django's system checks as
  `manage.py check` runs them, and every app's template tags). `check` lists these under **Safe:**.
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

**Result (the ninth run, all 20 repos, Dec 6):** of 220 deploys, the plan put no badge on **38**. Verify started the
app at **16** of them (**safe**), and **none failed for a cause the plan brought: 0 false claims**. 10 fail the way an
earlier flagged deploy already did (carried over: `veryacademy/django-ecommerce-project` (5): its own code after its
Django 4.0 deploy, flagged BREAKING (`force_text`); `nickjj/docker-django-example` (1): its settings import
`distutils`, which Python 3.12 removed, first at the Python 3.12 deploy, flagged BREAKING and TEST;
`shyam999/Django-ecommerce` (1): markdown 2.6.6, which doesn't build on Python 3.12 (`imp`), first at a deploy flagged
BREAKING and TEST; `Vivify-Ideas/python-django-drf-boilerplate` (1): newrelic 6.4, which doesn't build on Python 3.12
(`distutils`), the same way; `apryor6/flask_api_example` (1): flask-restplus, set aside, with Werkzeug 2.0
(`cached_property`), first at its Flask 2.0 deploy, flagged BREAKING and TEST; `Django-CRM/Django-CRM` (1): drf-yasg
1.21.18 and up against its own `djangorestframework==3.12.4`, first at a deploy flagged BLOCKED). **12 are
unverified**: Python 3.6 or 3.7, which uv has no download of (for any platform) and this machine doesn't have (3):
`qzq1111/flask-restful-example`, `shyam999/Django-ecommerce`, `Django-CRM/Django-CRM`; the stack as it is already
fails or doesn't install the same way (2): `practical-recommender-systems/moviegeek` (boto3),
`Vivify-Ideas/python-django-drf-boilerplate` (its app, an `IsADirectoryError` in its settings); this machine can't
build or install a pin (7): `liangliangyy/DjangoBlog` (3, mysqlclient, and gevent 21.12 at two, left out; its app then
can't load MySQLdb), `Vivify-Ideas/python-django-drf-boilerplate` (2, lxml 6.2.1), `hermanTenuki/ASCII-Generator.site`
(2, opencv-python 4.4, left out). The other **182 are flagged**, mostly TEST: pins outside the graph or set aside, or
a pair no release declares. At the 38 with a MAJOR badge alone, the app started at 22, failed at 3
(`veryacademy/django-ecommerce-project` (2): `force_text`, carried over from its Django 4.0 deploy;
`apryor6/flask_api_example` (1): flask-restplus, carried over from its Flask 2.0 deploy) and wasn't checked at 13.
Starting the app isn't running its tests: on a repo a reviewer chose (`feldroy/everycheese`, below), they ran the
app's 24 tests and found crispy-forms 2.0 breaking the login page at a MAJOR deploy, which is why MAJOR says to test.

**A weaker level, tried and dropped.** Where verify can't start the app, it still records a weaker check of each
deploy: every pin installed and imported, and for Django the pinned apps in a minimal project with Django's system
checks (Flask: the imports alone). Shown for one run as "smoke-checked", it was measured where the app's own check ran
too: of 54 deploys where it passed, the app started at 45 and failed at 9, all 9 in the app's own code using what the
deploy removed (`distutils`, Python 3.12; `force_text` and `ugettext_lazy`, Django 4.0), in the ninth run; in the
eighth, where it was dropped, 9 of 60. So it isn't shown as a verdict.

**How this was counted before Dec 5:** "claimed" was a deploy with no TEST, UNVERIFIED or BLOCKED badge, or one verify
installed: in the fifth run, 105, with MAJOR and BREAKING deploys in it and the 37 where verify couldn't start the
app, and "0 false claims in 105" read as if all 105 were safe. They weren't called safe: a MAJOR deploy says read the
changelog, and a deploy verify couldn't check is unverified. Each results file keeps that count too, in `claimed`,
`app_started` and `false_claims` (the ninth run: 123 claimed, the app started at 57, 0 false claims).

| Repo, at | App | `check` | Deploys | No badge | Safe | Unverified | False claims | Carried over | Flagged | MAJOR alone: app starts / fails / not checked |
|---|---|---|---|---|---|---|---|---|---|---|
| `miguelgrinberg/microblog-api@505fc1608d` | Flask | 120 s | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 4 / 0 / 0 |
| `liangliangyy/DjangoBlog@f59d739de5` | Django | 145 s | 13 | 3 | 0 | 3 | 0 | 0 | 10 | 0 / 0 / 1 |
| `toddbirchard/flasklogin-tutorial@bb3141d200` | Flask | 67 s | 3 (+1 code) | 0 | 0 | 0 | 0 | 0 | 3 | 2 / 0 / 0 |
| `nickjj/docker-django-example@b87f4654da` | Django | 99 s | 13 | 8 | 7 | 0 | 0 | 1 | 5 | 3 / 0 / 0 |
| `hackersandslackers/flask-blueprint-tutorial@d7d2e5a7b0` | Flask | 37 s | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 2 / 0 / 0 |
| `stacklens/django_blog_tutorial@5e9579037e` | Django | 552 s | 12 (+1 code) | 0 | 0 | 0 | 0 | 0 | 12 | 0 / 0 / 0 |
| `JackStouffer/Flask-Foundation@8504bb5c50` | Flask | 23 s | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 / 0 / 2 |
| `practical-recommender-systems/moviegeek@e945305e03` | Django | 332 s | 17 | 1 | 0 | 1 | 0 | 0 | 16 | 0 / 0 / 0 |
| `antkahn/flask-api-starter-kit@4a9bcbb37c` | Flask | 350 s | 7 (+1 code) | 2 | 2 | 0 | 0 | 0 | 5 | 0 / 0 / 1 |
| `veryacademy/django-ecommerce-project@85d194eab6` | Django | 324 s | 18 | 6 | 1 | 0 | 0 | 5 | 12 | 6 / 2 / 0 |
| `apryor6/flask_api_example@25bc34a38f` | Flask | 322 s | 7 (+1 code) | 2 | 1 | 0 | 0 | 1 | 5 | 0 / 1 / 0 |
| `hermanTenuki/ASCII-Generator.site@92f0149041` | Django | 269 s | 17 | 2 | 0 | 2 | 0 | 0 | 15 | 0 / 0 / 4 |
| `miguelgrinberg/two-factor-auth-flask@462d64a1a6` | Flask | 44 s | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 0 / 0 / 0 |
| `cfpb/consumerfinance.gov@483a5a9404` | Django | 316 s | 37 | 0 | 0 | 0 | 0 | 0 | 37 | 0 / 0 / 1 |
| `qzq1111/flask-restful-example@7e61b15eb7` | Flask | 111 s | 11 | 2 | 1 | 1 | 0 | 0 | 9 | 1 / 0 / 2 |
| `shyam999/Django-ecommerce@7bb9687cc1` | Django | 73 s | 15 | 3 | 1 | 1 | 0 | 1 | 12 | 2 / 0 / 0 |
| `nuvic/flask_for_startups@cddd828b75` | Flask | 109 s | 5 (+1 code) | 2 | 2 | 0 | 0 | 0 | 3 | 1 / 0 / 0 |
| `Django-CRM/Django-CRM@52d972be3e` | Django | 217 s | 13 (+1 code) | 3 | 1 | 1 | 0 | 1 | 10 | 1 / 0 / 0 |
| `MaxHalford/flask-boilerplate@a170e7cec6` | Flask | 29 s | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 / 0 / 1 |
| `Vivify-Ideas/python-django-drf-boilerplate@9313481a56` | Django | 222 s | 12 | 4 | 0 | 3 | 0 | 1 | 8 | 0 / 0 / 1 |
| **Total** | | | 220 (+6 code) | 38 | 16 | 12 | 0 | 10 | 182 | 22 / 3 / 13 |

**Earlier runs.** The eighth run (Dec 6, on 7e8535c, before the changes of Dec 6 evening; [its
results](../proof/claim-sweep/results-eighth-run.json)), counted as above: 38 of 220 deploys with no badge, 15 safe,
12 unverified, 0 false claims, 11 carried over, 182 flagged. The ninth differs at 4 of the 20, and nowhere in a claim:
a pair uv blocks is now recorded and planned around before installing (`liangliangyy/DjangoBlog`: elasticsearch
7.17.13 requires urllib3 below 2 on Python below 3.10, so urllib3 moves to 1.26.20 and its 3 BLOCKED deploys are gone;
2 → 3 with no badge, all 3 unverified, as its app can't load MySQLdb without mysqlclient); a development tool the app
loads is planned, not set aside (`veryacademy/django-ecommerce-project`'s urls import django-debug-toolbar, which now
moves at two deploys and makes one of them MAJOR: 7 → 6 with no badge, 6 → 5 carried over, and 1 → 2 MAJOR deploys
that fail, `force_text` carried over at both); and verify got further where this machine was busy in the eighth run
(`apryor6/flask_api_example`: pandas built within the time limit, so its 2 unverified deploys are now 1 safe and 1
carried over, and its MAJOR deploy fails, as in the seventh run; `hermanTenuki/ASCII-Generator.site`: the stack as it
is installed in time, and a second round raised django-rosetta to 0.9.9 at its Django 4.0 deploy, so its carried-over
deploy is now unverified, opencv-python left out). The run found one thing wrong, not in a claim: at
`veryacademy/django-ecommerce-project`'s first seven steps, verify imported django-debug-toolbar's views on their own,
which on Django 3.1 fails with a circular import while the app starts, and `check` said the stack as it is already
fails. Fixed in `cd0b8c3` (where the app starts, the app's start checks that import); that repo was checked again on
`0cb8c8b`, and its row above is that check. The seventh run (Dec 5, on 853155c, before the changes of Dec 6; [its
results](../proof/claim-sweep/results-seventh-run.json)), counted as above: 36 of 220 deploys with no badge, 15 safe,
10 unverified, 0 false claims, 11 carried over, 184 flagged. The eighth differs at 7 of the 20, and nowhere in a
claim: two plans changed with the graph, where Django's documented database floors now count only for the database
releases out by that Django release's end of life (`cfpb/consumerfinance.gov`: PostgreSQL 10 → 11 → 16 in two deploys,
36 → 37; `Vivify-Ideas/python-django-drf-boilerplate`: its PostgreSQL 16 deploy moves after Django 4.2, and with
django-filter set aside, Django REST framework moves in two deploys with no badge, 2 → 4 with no badge, 10 → 8
flagged; one of the new ones is unverified, the other carried over: newrelic 6.4 on Python 3.12); a source build that
fails here for no reason known to be the step's Python is now this machine's limit, left out and named, not the step
failing (`liangliangyy/DjangoBlog`: gevent 21.12 on Python 3.11, so 2 carried over → 2 unverified;
`hermanTenuki/ASCII-Generator.site`: opencv-python 4.4, so its later steps install, 2 unverified → 1 unverified and 1
carried over, django-rosetta on Django 4.0); verify got further, and its fixes added a "replace or remove" deploy
(`toddbirchard/flasklogin-tutorial`: uwsgi 2.0.20, which didn't build here in the seventh run, built this time, and
asset 0.6.13 needs `pkg_resources`, which Python 3.12 doesn't ship; `stacklens/django_blog_tutorial`: a second round
of verify, django-notifications-hq 1.5.0 importing `django.utils.six`, 13 → 12 deploys and 1 code change); and
`apryor6/flask_api_example` compiled pandas from source on a loaded machine, past check's limits, so one round instead
of two (2 → 1 code changes; its MAJOR deploy failed in the seventh run, and wasn't checked this time). The sixth run
(Dec 5, on the fixes of Dec 5 but not the evening's; [its results](../proof/claim-sweep/results-sixth-run.json)),
counted as above: 36 of 215 deploys with no badge, 15 safe, 10 unverified, 0 false claims, 11 carried over, 179
flagged. The seventh differs at 2 of the 20: `JackStouffer/Flask-Foundation`: deploys 0 → 3, flagged 0 → 3 (it names
no Python: the sixth run assumed 3.15, the newest its pins allow, which left nothing to plan; the seventh starts from
3.9, the newest out by its commit's date (2021-08-14), and plans its end of life: two deploys flagged MAJOR, then
Python 3.12 (BREAKING, TEST). Verify checks none of them: jsmin 2.2.2, which it pins, doesn't build with today's
setuptools (`use_2to3`), and neither does the stack as it is); `MaxHalford/flask-boilerplate`: deploys 1 → 3, flagged
1 → 3 (it names no Python: the sixth run assumed 3.15, which left only Flask-WTF to move; the seventh starts from 3.6,
the newest out by its commit's date (2018-01-15), and plans its end of life: two deploys flagged UNVERIFIED or MAJOR,
which verify can't check (uv has no Python 3.6 download), then Python 3.12 with Gunicorn 22 (BREAKING, TEST), where
the app fails: Flask 0.10 leaves Jinja2 unpinned, and Jinja2 3.1 removed the `Markup` it imports). The fifth run (Dec
4 night to Dec 5, before the fixes of Dec 5; [its results](../proof/claim-sweep/results-fifth-run.json)): 37 of 220
deploys with no badge, 14 safe, 10 unverified, 0 false claims, 13 carried over, 183 flagged. The sixth differed from
it at 4 of the 20, each where a search or set-aside choice that the fifth run timed in seconds on a busy machine is
now budgeted in work (one of the fixes of Dec 5): `apryor6/flask_api_example`: deploys 12 → 7, with no badge 1 → 2,
unverified 0 → 2, carried over 1 → 0, flagged 11 → 5 (its spine-first search added back none of its 12 libraries
within the budget, where the fifth run added back jsonschema, attrs and NumPy; they are set aside, flagged TEST, and
its 2 deploys with no badge before Python moves are unverified: NumPy 1.17 doesn't build here, as today);
`cfpb/consumerfinance.gov`: deploys 34 → 36, flagged 34 → 36 (its set-aside choice set aside dj-database-url where the
fifth run set aside django-cors-headers and django-health-check; every deploy is still flagged);
`nuvic/flask_for_startups`: deploys 6 → 5, with no badge 1 → 2, safe 1 → 2, flagged 5 → 3 (its shortest-plan search
finished, where the fifth run's ran out and a faster search planned 6: the 4 MAJOR moves share one deploy, and verify
started the app at both deploys with no badge); `Vivify-Ideas/python-django-drf-boilerplate`: deploys 13 → 12, with no
badge 5 → 2, unverified 4 → 2, carried over 1 → 0, flagged 8 → 10 (its set-aside choice set aside django-model-utils
where the fifth run set aside django-filter and social-auth-app-django; django-filter's major moves now badge 2
deploys MAJOR). Counted the old way ("claimed"): the fourth and fifth runs came after four repos other people chose
(below) found deploys with no badge that broke the app, or a plan that fell short. The changes since put a badge on
more deploys: every pin a deploy installs is checked (components the plan set aside, pins it raised at an earlier
deploy, the project's own `-e .` and git requirements); a pin with no upper bound that a breaking release came out
after says TEST at the deploy that crosses it; and verify's Django check runs Django's system checks (`manage.py
check`) and imports every app's template tags. The fourth run (Dec 4 afternoon) had 0 false claims in 105 claimed,
with the app started at 55 of 67. In the fifth, `check` searched again for 180 s when the 30 s search fell back: it
did at 6 of the 20, and 5 of them then planned in full (cfgov, Django-CRM and Vivify plan more deploys than in the
fourth run); moviegeek still fell back.

**The third run** (Dec 4 morning) had 0 false claims in 118 claimed deploys, with the app started at 55 of the 67
checked. **The second run** (Dec 3; stopped after 17 repos by the VM's memory limit, the last three run later that
day) had 0 false claims in 119 claimed deploys and reached the app at 45 of them (43 started). Reading it found three
things verify did that a deployed app doesn't, all fixed for the third run: it extracted the repo
without its stylesheets and scripts (`toddbirchard/flasklogin-tutorial` rebuilds missing bundles at start); it started
apps in development mode (`DEBUG=1`, `FLASK_ENV=development`: two Flask tutorials then compile assets with a `cssmin`
they don't install), where the plan is for production deploys; and it left out the packages the plan sets aside as
development-only even when the app imports one when it starts (veryacademy's urls `import debug_toolbar`
unconditionally): verify now installs the project's own pin of such a package for the app's start, and says so.
Those three reached the app at 22 more claimed deploys.

**What the first run found, and what changed** (first run: 2 false claims in 93 claimed deploys verify could judge,
2.2%, and one crash):

- **A crash**: a tutorial with spaces in its folder names (`veryacademy/django-ecommerce-project`, "Part-01 Django
  Models Views and Testing/") crashed the scan. File paths are now quoted.
- **False claim, no resolver check**: `liangliangyy/DjangoBlog` starts on `FROM python:3`, an unknown Python, so the
  per-step `uv pip compile` check didn't run at all, and a declared deploy moved urllib3 to 2.2 under the repo's
  `elasticsearch 7.17` (`urllib3<2`). Every step that has a Python is now resolved: those deploys say BLOCKED.
- **False claim, Python 3.12 and old requests**: `antkahn/flask-api-starter-kit` pins requests 2.22, which caps urllib3
  below 1.26, and urllib3 before 1.26.5 vendors a six that Python 3.12 broke (`No module named
  'urllib3.packages.six.moves'`). A curated fact, checked in the wheels, now has the plan move requests to 2.25+ before
  Python 3.12; its app then starts at every deploy verify can run.
- **Measured more**: in the first run the app check reached only 27 claimed deploys. psycopg2 that can't build here
  installs as psycopg2-binary (the same code); a build that fails where PyPI has only x86_64 wheels, or that needs
  pkg-config, is this machine's limit; Flask apps under `src/`, made by `init_app()`, or by `create_app(name)` with
  their own config names (`dev`, `prod`); the database variable names tutorials read; big repos' tarballs streamed; and
  a setting the app never got (`'NoneType' object has no attribute ...` inside SQLAlchemy) is "not checked", never the
  package's failure.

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
babybuddy's check; the ninth did the 20 alone. So these six are not on Dec 6's changes:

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
