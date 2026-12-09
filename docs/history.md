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
- Dec 6, night: a missing field is never a declaration. A release that says nothing about Python (no
  `requires_python`, classifiers or wheels on PyPI: Flask-Bcrypt 0.7.1, Flask-Mail 0.9.1, itsdangerous 0.24) or
  Node.js (no `engines` field: bootstrap 4, jquery 3, react-dom 17) was compatible with every release of it, labelled
  `requires_python` or `no-engines-field`, so a step that needed such a pair had no badge; each pair is now `UNDECLARED`,
  and that step says TEST. An `engines` range with a space after its operator (express 4: `>= 0.10.0`) was read as
  saying nothing; it is read now. 65,097 → 63,589 `COMPATIBLE_WITH`, 29,600 → 30,926 `UNDECLARED`. albumy's plan moves
  Flask-Mail to 0.10, which declares its Python, before the Python 3.12 deploy (python-dotenv moves a deploy later,
  MAJOR); the other example plans are unchanged.

## Claim sweep: earlier runs

The [claim sweep](try-other-repos.md#claim-sweep) ran eleven times, Dec 3 to 9: nine times on the same 20 repos, and
the tenth and eleventh on those 20 and 3 more; the page shows the eleventh, and the tenth, first contact for all
23, is [below](#the-tenth-run-dec-8-first-contact). The earlier runs' rows: [ninth
run](../proof/claim-sweep/results-ninth-run.json), [eighth run](../proof/claim-sweep/results-eighth-run.json), [seventh
run](../proof/claim-sweep/results-seventh-run.json), [sixth run](../proof/claim-sweep/results-sixth-run.json), [fifth
run](../proof/claim-sweep/results-fifth-run.json), [fourth run](../proof/claim-sweep/results-fourth-run.json), [third
run](../proof/claim-sweep/results-third-run.json), [first run](../proof/claim-sweep/results-first-run.json) (the
second run's weren't kept). In the earlier runs each repo started with more than 3 GB available (3.5 GB from the
fourth run), and the load and headless-browser conditions began with the sixth. The last four runs are on the fixes of
Dec 5 (verify's settings and Flask app discovery, configuration errors a deploy brings, caps below curated breaking
releases, and a search budget that counts work); the last three also on the evening's (a repo that names no Python
starts from the newest one out by its commit's date, a requirement whose name starts with "http" is no longer skipped
as a URL, a known Node.js break of an npm package only the lock file pins flags the Node.js deploy, and webpack 4.47.0
for Node.js 18 and later); the last two also on Dec 6's, and the last on Dec 6 evening's (a development tool the app
loads is planned, not set aside; a package installed from the project's own folder that imports the app is checked
with the app; a pair uv blocks is recorded and planned around before installing).

**How this was counted before Dec 5:** "claimed" was a deploy with no TEST, UNVERIFIED or BLOCKED badge, or one verify
installed: in the fifth run, 105, with MAJOR and BREAKING deploys in it and the 37 where verify couldn't start the
app, and "0 false claims in 105" read as if all 105 were safe. They weren't called safe: a MAJOR deploy says read the
changelog, and a deploy verify couldn't check is unverified. Each results file keeps that count too, in `claimed`,
`app_started` and `false_claims` (the ninth run: 123 claimed, the app started at 57, 0 false claims).

### The tenth run (Dec 8, first contact)

As the claim-sweep page gave it until Dec 9 ([its results](../proof/claim-sweep/results-tenth-run.json); the re-runs:
[results-rerun.json](../proof/claim-sweep/results-rerun.json)): on commit `9553318`, Dec 8, 08:02–10:14, with 39
breaking releases in the graph (51 since), the first contact for all 23 repos.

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
its tests: on a repo a reviewer chose (`feldroy/everycheese`, [reported apart](try-other-repos.md#repos-the-developer-didnt-choose-reported-apart)), they ran the app's 24 tests and found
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

#### After fixes found by the tenth run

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
found by this sweep, so not first contact; the first-contact numbers are the table above.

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

### Earlier runs

**The ninth run** (Dec 6, on commit `532079f`, with one repo checked again on `0cb8c8b`, said below the table; [its
results](../proof/claim-sweep/results-ninth-run.json)), as the claim-sweep page gave it until Dec 8: one repo at a
time, each started only with more than 3.5 GB of memory available, the 1-minute load under 6 and no other
project's headless browser running. Of 220 deploys, the plan put no badge on **38**. Verify started the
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
Starting the app isn't running its tests: on a repo a reviewer chose (`feldroy/everycheese`, [reported
apart](try-other-repos.md#repos-the-developer-didnt-choose-reported-apart)), they ran the
app's 24 tests and found crispy-forms 2.0 breaking the login page at a MAJOR deploy, which is why MAJOR says to test.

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

**One repo checked again in the ninth run.** In the run on `532079f`, verify imported django-debug-toolbar's views on their own at
`veryacademy/django-ecommerce-project`'s first seven steps; on Django 3.1 that fails with a circular import while the
app starts, and `check` said the stack as it is already fails. Fixed in `cd0b8c3` (where the app starts, the app's
start checks that import), and that repo was checked again on `0cb8c8b`: its row above is that check, and no other
repo's results have a circular import.

**Earlier runs.** The eighth run (Dec 6, on 7e8535c, before the changes of Dec 6 evening; [its
results](../proof/claim-sweep/results-eighth-run.json)), counted as on that page: 38 of 220 deploys with no badge, 15
safe, 12 unverified, 0 false claims, 11 carried over, 182 flagged. The ninth differs at 4 of the 20, and nowhere in a
claim: a pair uv blocks is now recorded and planned around before installing (`liangliangyy/DjangoBlog`: elasticsearch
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
`0cb8c8b`, and its row in the table is that check. The seventh run (Dec 5, on 853155c, before the changes of Dec 6;
[its results](../proof/claim-sweep/results-seventh-run.json)), counted as on that page: 36 of 220 deploys with no
badge, 15 safe, 10 unverified, 0 false claims, 11 carried over, 184 flagged. The eighth differs at 7 of the 20, and
nowhere in a claim: two plans changed with the graph, where Django's documented database floors now count only for the
database releases out by that Django release's end of life (`cfpb/consumerfinance.gov`: PostgreSQL 10 → 11 → 16 in two
deploys, 36 → 37; `Vivify-Ideas/python-django-drf-boilerplate`: its PostgreSQL 16 deploy moves after Django 4.2, and
with django-filter set aside, Django REST framework moves in two deploys with no badge, 2 → 4 with no badge, 10 → 8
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
counted as on that page: 36 of 215 deploys with no badge, 15 safe, 10 unverified, 0 false claims, 11 carried over, 179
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

## The naive baseline, dropped

CI used to run one more job per repo: the plan's end state in one deploy, on the start's Python. It never installed,
but that said little, because it kept the old Python (Django 5.2 doesn't run on Python 3.8 whatever the order). It was
dropped on Dec 3; the 68 stacks are the plans' own.
