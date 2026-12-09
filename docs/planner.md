# How Lockstep plans

Deep material moved out of the README: what the step flags mean, the example plan in full, the search, and how each
edge is known. The README's [first screen](../README.md) has the short version.

## Step flags

A plan calls a step **declared compatible** when every pair of releases it touches is vouched for by the packages'
own metadata or by a cited curated fact. That is evidence, not a guarantee, so a step is flagged whenever it is not
enough:

- **LOCKSTEP:** no order of single upgrades works, so the step moves several components in one deploy, and says why.
- **BREAKING:** the step crosses a release that changes an API ([`data/curated/breaking.yml`](../data/curated/breaking.yml):
  Django 3.0, 4.0 and 5.0, NumPy 1.24 and 2.0, pydantic 2, SQLAlchemy 1.4 and 2.0, pandas 2.0, Pillow 10, PyJWT 2.0, Celery 5, Flask 2.0,
  2.3 and 3, Channels 4, Wagtail 3, 5 and 6, Python 3.12, Express 5, webpack 5, Create React App 5, ESLint 9), with its
  migration notes. Your code may have to change.
- **MAJOR:** the step moves a library to a new major version that `breaking.yml` has no notes for (semver: the API may
  change; not for runtimes, databases, OS releases or calendar versions). Read the changelog.
- **TEST:** the step relies on support nobody declared, with the reasons in parentheses: an *undeclared pair* (the
  package's requirements allow it, its classifiers never declared it; or the release says nothing at all, no
  `requires_python`, classifiers or wheels on PyPI, no `engines` on npm: Flask-Bcrypt 0.7.1, bootstrap 4, as a missing
  field is never a declaration), *pins outside the graph* that don't declare
  what the step moves to (below), or *set-aside pins*: a component the plan set aside stays installed as pinned, and
  its graph edges don't declare what the step moves to. Every pin a step installs is checked there, at the version
  installed there: one the plan raised at an earlier step is read at its new version (babybuddy's easy-thumbnails 2.8.1,
  raised for Django 3.2, declares up to Django 4.0, so the Django 4.1 step says TEST). A library whose only statement
  about Python is its classifiers (no `requires_python`: pip installs it anywhere) is kept on a newer Python, with this
  TEST, when every release that declares that Python is past a breaking release (alerta's PyJWT 1.7, which imports what
  PyJWT 2.0 removed): a classifier is not a requirement. Nor is a range with no upper bound written before a breaking
  release: a pin outside the graph whose only statement is `SQLAlchemy>=1.0`, or an old source release with no requirements in its PyPI
  metadata at all (uv's resolution shows it needs the product), says TEST at the step that runs it past a breaking
  release that came out after it (flaskbb's SQLAlchemy-Utils 0.36.8, July 2020, fails on SQLAlchemy 1.4, March 2021:
  `cannot import name '_ColumnEntity'`). One that came out after says nothing either way and is listed as not checked.
  (The graph's own edges count a bare lower bound only for the major versions out when it was written.)
  Requirements installed from source stay in the pin set: `-e .` (the project itself: flaskbb's plugins require
  FlaskBB, so without it nothing resolved) and git or archive URLs, which the resolver and verify install from a copy
  of the project's code; a git requirement has no PyPI metadata, so it is listed as not checked where a step moves what
  it needs.

The CLI, `lockstep check` and the explorer use these same six words. Each step in `lockstep plan` ends with one
`do:` line, what to change for that deploy (`do: move to Python 3.12; pin django==4.2.30 sqlparse>=0.3.1; then test
it`), and its first reason; `-v` gives every reason, every pin check and what the packages declare.
- **UNVERIFIED:** the step moves a version older than the graph covers into the graph, or moves a partner of a version
  the plan leaves as it is (older than the graph with no release that fits, or newer than the graph); test it by hand.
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
3. **An independent resolver.** `uv pip compile` looks for a version of every pin with the step applied, for Linux and
   the step's Python. A step it can't resolve is **BLOCKED** and names the pin in the way. A package whose metadata can
   only come from a build that fails today (an old source release) is left out and named in a note. Resolving is not
   installing: a pin set uv resolves can still fail to import (Flask 2.0 with Werkzeug 3), which is what
   [`lockstep verify`](#installed-and-imported-lockstep-verify) checks.

Each step ends with one `do:` line: the OS, runtime and database moves, then the requirement lines it changes (`edits`
in the JSON and MCP): the newest patch of each release line it moves to, plus any pin it raises. They are the lines the
resolver checked, so a person or an agent can paste them as one deploy. They are built even when the checks don't run;
`-v` adds why each raise happened.

Without uv or the network, or with `--no-check`, the steps say these checks didn't run; nothing is reported as checked
that wasn't. The committed example plans carry their results (`lockstep build --plans`), so the explorer shows them
per step. A 2020 Django shop, `justdjango/django-ecommerce@260952e753`, is the case that motivated this:

```
$ lockstep plan je --until 2027-12-01                      (trimmed)
  8. Upgrade: django-allauth 0.39 → 0.54
      do: pin django-allauth==0.54.0
  9. Upgrade: Django 2.2 → 3.0  BREAKING
      do: pin django==3.0.14; then test it
      not checked: 2 pins say nothing about it: django-countries, django-crispy-forms
  …
  18. Upgrade: Django 4.1 → 4.2
      do: pin django==4.2.30 sqlparse>=0.3.1
      raised (-v): sqlparse 0.2.4 → >=0.3.1, which Django 4.2 requires
  …
  note: Resolver check (uv pip compile, independent of the graph): at every step, uv finds a version for each pin,
        for Linux and the step's Python. That rules out conflicting pins only: nothing was installed or imported.
```

Before, the plan went Django 4.1 → 4.2 with `sqlparse==0.2.4` still pinned, which pip rejects, and said every later
step was checked. django-allauth 0.39.1 declares Django up to 2.2 (by classifier; its `install_requires` says only
`Django >= 1.11`) and imports `django.utils.six`, which Django 3.0 removed: now that the catalog has the Django and
Flask plugins, the plan moves it first.

A lockstep step and two breaking releases, from the illustrative `dashboard-2022` example:

```
$ lockstep plan dashboard-2022 --until 2027-12-01                (an illustrative Ubuntu 22.04 VM; trimmed)
 10. Upgrade the OS: Ubuntu 22.04 → 24.04, Node.js 12 → 18, PostgreSQL 14 → 16, Python 3.10 → 3.12
     — in lockstep with Create React App (react-scripts) 4 → 5  LOCKSTEP  BREAKING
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

### Installed and imported: lockstep verify

`lockstep verify <stack>` (MCP `lockstep_verify`) installs each step's whole pin set in a throwaway virtualenv made by
uv, for that step's Python, and imports every pinned package's top-level modules
([`lockstep/verify.py`](../lockstep/verify.py)). It takes minutes, not seconds, so it is its own command rather than
part of the 30 s plan budget. For each step it reports:

- **imports**: every module imported;
- **FAILS TO IMPORT**: the module, the error and the traceback. When the failure is between two releases the graph covers
  (the package whose code made the import, and the one it reached into), it becomes a `FAILS_WITH` edge carrying the
  error and traceback, in place of the edge that let the planner pick the pair, and the plan is made again around it
  (up to 3 rounds). A package whose metadata names nothing of the other (django-compressor 2.4 and Django) gets the
  observed requirement recorded with it, when another of its releases declares the one it failed with, so the next
  round moves it first; when none does, the output says the plan can't route around it;
- **DOESN'T INSTALL**: the package that won't build; a fact too when the build failed because of the step's Python
  (`distutils` or `imp` gone), not this machine (a missing compiler or `pg_config`);
- **not checked**: when uv can't provide the step's Python (it has no download of 3.6 or 3.7 for any platform, and none
  is installed). Not a failure, and never a fact;
- **left out, can't be built here**: a package with no wheel for this machine (this Python, OS and architecture) that
  the machine can't build (no `pg_config`, no compiler, or a source build that fails here for no reason known to be the
  step's Python: vitorfs/bootcamp's gevent 24.2.1, whose Python 3.8 Linux wheels are x86_64 only) is named and left out,
  and the rest of the step is still installed and imported. When another pin then brings in a different version of it
  (privacyidea v3.3: cryptography 2.8 left out, and pyOpenSSL 19.1 got cryptography 47 from uv), what fails in or
  through that stand-in is "not checked", never the step's or the app's failure;
- a pin found only in a lock file (perhaps a stale `Pipfile.lock` the app no longer uses) never blocks a step: when it
  alone conflicts, the step is installed without it, and it is named;
- a package **outside the graph** that fails to import gets a tested fix: the step is installed again with that package
  unpinned, and if uv's pick imports, the hint says to raise the pin to it; if not, to replace or remove it first;
- a dependency outside the graph that the step's Python can't build (pathtools 0.1.2, whose `setup.py` imports `imp`,
  under watchdog 0.10.2 on Python 3.12) is dropped by unpinning what needs it (uv's resolution of the start says which),
  and the step is installed and imported again: raise watchdog, drop pathtools;
- **the next round plans those fixes in**: each tested raise or drop goes into the plan's own pin line for that step and
  the later ones, and the step is installed and imported again (up to 3 rounds). greyli/albumy: round 1, steps 4 and 5
  fail (flask-whooshee 0.7, pathtools); round 2, step 5 fails on flask-moment 0.9; round 3, all 5 steps install and
  import, and CI runs its `create_app()` and pages at every step;
- **Django apps, as a project uses them**: every pinned Django app (an `apps.py`, or a `models.py` in a package built for
  Django, one package deep: `allauth.account`, `rest_framework.authtoken`) goes into `INSTALLED_APPS` of a minimal
  project with Django's contrib apps, `django.setup()` runs, and each app's `models`, `urls` and `views` are imported.
  An app whose code fails during setup is that app's failure, and the others are set up again without it. On
  justdjango/django-react-ecommerce, top-level imports passed on Django 4.0, while `rest_auth.urls` fails
  (`from django.conf.urls import url`) and so does `rest_auth.views` (`ugettext_lazy`);
- **Django projects, set up and checked**: the project's own settings module (the one its `manage.py` names, else the
  one its deploy files set: `wsgi.py`, Dockerfile, docker-compose, Procfile, `app.json`, `.env` examples, CI and
  development ones last; else its settings package, a production module first), `django.setup()` (which imports every
  app's admin), its `ROOT_URLCONF`, Django's system checks as `manage.py check --settings=<module>` runs them, every
  installed app's template tags, every migration module (as `migrate` imports them, with no database) and every other
  module of the project's own apps, tests aside. No database is migrated and no page rendered, and the Safe: line
  says so. babybuddy/babybuddy@v1.5.0's `manage.py` names no settings module; its
  docker-compose file does. With it, django-import-export 2.4's admin fails the checks on Django 4.1, and
  easy-thumbnails 2.8.1's template tags don't import on Django 5.1 (`get_storage_class`). A check error is the app's
  failure at that step. When verify can't start the app, the summary's first words say so ("your app not started");
- **Flask apps, started**: verify fetches the project's code (GitHub's tarball of the scanned ref, or a copy of the
  scanned directory) and, in each step's venv, imports the module a Procfile, Dockerfile or `.flaskenv` names (else
  `app.py`, `wsgi.py`, `autoapp.py`, a package with `create_app`), calls the factory, counts routes, on SQLite runs
  `db.create_all()` in a scratch file, and imports every module of the app's package (tests aside). A failure in an installed package's code is that package's (and is raised or
  recorded like an import failure); one in the app's own code that names a package (`cannot import name 'ImmutableDict'
  from 'werkzeug'`) fails the step; configuration and database-server errors are "not checked". On
  tomasrasymas/flask-restful-api-template the app starts with SQLAlchemy 1.3 and fails `db.create_all()` with 1.4
  (Flask-SQLAlchemy 2.3.2 assigns to SQLAlchemy 1.4's immutable URL);
- a step whose modules need a configured app, or whose packages this machine can't build, is counted apart in the
  summary ("import with parts not checked"), never as passing;
- **the stack as it is comes first, as step 0**: what it fails on is listed as "the stack as it is, with its current
  pins, fails on this machine too (not caused by this plan)", with the error and, when the error points at this
  machine, the likely cause (a time-zone name its database lacks, a C library it doesn't have); otherwise where to
  look. A later step that fails only those ways is counted as such, not as a failure of the plan. When step 0 doesn't install here at all (a build this machine can't do, a requirement from source that
  doesn't fetch), the summary starts "verify could not run here: <reason>": a deploy may have what this machine lacks,
  so that is never called your stack's failure. An optional part of a package that needs what the package doesn't
  install (django-extensions' MongoDB app and mongoengine), and a module of a package this machine couldn't build
  (psycopg2), are "not checked", not failures. Where the failing package declares no requirements in its metadata (alembic 0.9.6, an old sdist), the
  output says that is why the plan can't route around it: there is no edge to record the failure on.
  cosmic-byte/flask-restplus-boilerplate: alembic 0.9.6 with its SQLAlchemy, bcrypt 3.1.4, and an unpinned MarkupSafe 3
  under Jinja2 2.11 fail today; 7 of its 9 steps fail only that way, 2 add failures of their own;
- each Python gets its own uv cache, so a wheel uv built from an old sdist under Python 3.8 can't stand in
  for the build a fresh Python 3.12 deploy has to do.

On `greyli/bluelog` (a 2021 Flask blog, 36 pins), on an ARM64 Linux VM:

```
$ lockstep verify bluelog
   now the stack as it is  imports: 35 modules  (11 s)
        left out, can't be built here (the rest was installed and imported): psycopg2 2.8.4 (pg_config: …)
    1. Upgrade: alembic 1.4 → 1.14, flake8 3.7 → 7.3, Flask-Login 0.5 → 0.6, Flask-WTF 0.14.3 → 1.2.2, …
    2. Upgrade: Flask-SQLAlchemy 2.4 → 3.0 — in lockstep with Flask 1.1 → 2.3, click 7.1 → 8.1, …  FAILS TO IMPORT
        import flask_moment (flask-moment 0.9.0): ImportError: cannot import name 'Markup' from 'jinja2'
        hint: flask-moment is outside the graph, so the plan doesn't move it. Raise flask-moment==0.9.0 to
              flask-moment==1.0.6 in this step: installed with the step's other pins, it imports
    3. Upgrade: Flask-SQLAlchemy 3.0 → 3.1 — in lockstep with SQLAlchemy 1.4 → 2.0.58  FAILS TO IMPORT
        import flask_moment (flask-moment 0.9.0): … (the same fix)
    4. Upgrade: Python 3.9 → 3.12  FAILS TO IMPORT
        import editor (python-editor 1.0.4): ModuleNotFoundError: No module named 'distutils'
        hint: python-editor is outside the graph, so the plan doesn't move it, and no release of it imports with this
              step (uv picked 1.0.4): replace or remove python-editor==1.0.4 first, in its own deploy

  3 of 4 steps fail  (27 s)
```

Every failure here is a package the graph doesn't cover (flask-moment, python-editor), so there is no fact to record
and no replan; the hints are the fix. When the failing pair is in the graph, the run records it and plans again.

**`lockstep check owner/repo`** does all of it in one command, on a throwaway copy of the store: scan, plan, verify,
then a short summary. On `testdrivenio/flask-on-docker@957eb97a1c` (Dec 9: 85 s, with verify's uv caches emptied
first):

```
  Scan:    7 components in the graph, Python 3.8
  Plan:    6 deploys (2 MAJOR, 1 LOCKSTEP, 2 BREAKING); not planned: Flask 2.2 → 3.1, Gunicorn 23.0 → 27.0
  Verify:  4 of 6 steps install and import everything checked; 2 import with parts not checked (modules that need a
           configured app or that your app's start checks instead, or packages this machine can't build) (72 s,
           Linux aarch64)
  Caps:    add jinja2<3.1, itsdangerous<2.1, werkzeug<2.1 to your requirements first: dependencies they don't pin
           moved on and break the stack as it is; verify found them in its last round (round 3), so not every step
           was checked with them yet: after the scan under Next, lockstep verify flask-on-docker --rounds 4
  Today:   the stack as it is, with its current pins, fails on this machine too (not caused by this plan): flask
           1.1.1 with werkzeug 3.0.6 (ImportError: cannot import name 'BaseResponse' from 'werkzeug.wrappers'); if
           it runs where you deploy it, the difference is this machine (its time-zone database, a wheel or C
           library it lacks) or a dependency your pins leave free
  Safe:    steps 1–2, 6 (no badge; verify installed each, imported every package and started your app there, with
           jinja2<3.1, itsdangerous<2.1 added (step 1's do: line; not yet with werkzeug<2.1, found in the last
           round): app created, every module of its package imported, its tables created on SQLite; no page
           rendered)
  Next:    lockstep scan testdrivenio/flask-on-docker@957eb97a1c --save, then lockstep plan flask-on-docker -v for
           every step's reasons and lockstep verify flask-on-docker for each step's imports.
```

The repo pins Flask 1.1.1 but not Werkzeug, Jinja2 or itsdangerous, so a fresh install today gets releases Flask 1.1
can't import (Werkzeug 3 has no `BaseResponse`): the stack as it is breaks before any upgrade. verify finds the caps
that make it import, each below the breaking release in the graph that broke it (Werkzeug 2.1, itsdangerous 2.1,
Jinja2 3.1), and step 1 raises Werkzeug to 1.0.1 with the OS move, so the app starts at every
step (`services/web/manage.py`, the folder the Dockerfile builds from). Steps 1, 2 and 6 have no badge and a started
app, so they are the ones `check` calls safe, naming the caps they were checked with.

The same machinery, run over the Flask ecosystem, made the curated import facts: `scripts/import_matrix.py` installs every
Flask extension's release lines with the Flask and Werkzeug lines the graph allows, and for each failure reads the
provider's wheels to find every release line that no longer has the name (`safe_str_cmp` is gone from Werkzeug 2.1 on,
`url_quote` from 3.0, `Markup` from Jinja2 3.1). Each pair goes into `data/curated/import-checks.yml`, and the build
turns it into a `FAILS_WITH` edge.

### Time budget

Every budget below is counted in work, not wall-clock time (`lockstep/clock.py`): states the search expands and
successors it generates, turned into seconds at the rate of the machine the budgets were set on (a 2-core ARM64 VM,
where a second of budget takes from half a second to a second). So the same stack gets the same plan on a busy
machine or a fast one: on wall-clock seconds, `feldroy/everycheese` planned 15 deploys in one run and 17 in the next.
A wall-clock guard at four times the budget stops a search on a much slower machine, and the plan's notes say so.
That holds for `lockstep plan`. `check` adds verify's rounds, which run against its time limit on the wall clock (10
minutes by default): it starts another round only if one as long as the last still fits, and each round can change
the plan it prints (a fix verify found, applied as a deploy or a raise). So on a faster machine `check` can print a
different plan for the same stack: `TabbycatDebate/tabbycat` got one round in the sixth claim sweep and two in the
seventh, which added a deploy that replaces or removes r-django-jet ([claim sweep](try-other-repos.md#claim-sweep)).

A plan gets a budget of 30 (`lockstep plan --budget SECONDS`; MCP `budget`), the set-aside fallback below included. The
budget is planning work, counted in the stack states the search makes, not seconds passed: up to 30 s on a 2-core
machine, so the same stack gets the same plan anywhere; a slower machine takes longer, and a wall-clock guard stops
the search at 4 times the budget ("30 s" elsewhere in these docs means this budget). Inside it the
exact search hands over to the faster one after 4 s once past 8,000 states, or with fewer than 2,000 (too slow to
finish: the faster searches then get 10 s each instead of 5), and after 12 s in any case. The server track (OS, Python,
databases, frameworks) is searched before the frontend. On tracks of 15 or more components the faster search may batch
library upgrades into one deploy. After strict searches that ran out of budget the relaxed exact search is skipped, and
relaxed planning first allows only the undeclared pairs the end state needs; 6 s are kept back so the last-resort
search always runs. Past the budget, `lockstep plan` returns the best plan found so far, says which
part was cut short, and gives the command for a longer search (wger 2.0: the last-resort plan in 30 s, the set-aside
plan with `--budget 180`). `lockstep check` searches once more by itself, for up to 180 s, when the first plan fell back
and its time limit leaves room (more than 7.5 minutes left), and otherwise prints the command: TabbycatDebate/tabbycat
(Django 3.2, DRF 3.11, Channels 2.4) fell back to moving Django alone in 30 s, every step TEST and none verified; the
longer search moves DRF to 3.15.1 and Channels to 3.0.5 before Django 4.0. The CI-proven example plans finish long before any of these limits.

### When a plan struggles

The exact search hands over to a faster weighted one when it runs out of budget, and says so. On a big Django app the
interleaving of many plugins' moves with each Django stepping stone can outgrow both; rather than end in the last
resort (undeclared support anywhere, with every Django step flagged TEST), [`lockstep/aside.py`](../lockstep/aside.py)
plans the core (OS, runtimes, databases, frameworks, and the libraries not tied to the framework), adds the plugins
back one at a time with a quick trial search, and sets aside the ones that don't fit. The rest is one plan; each
set-aside plugin gets a `TEST (set aside)` note giving the range it declares and naming the release that runs with the
plan's end state, the resolver still checks its pin as written, and each step that moves what it doesn't declare is
flagged TEST (set-aside pins). On wger 2.0 (22 components, with `--budget 180`): 20 deploys with 2 TEST steps and 2 of its
8 Django plugins set aside, in 93 s on the store as committed (26 deploys, 1 TEST step and 4 set aside in 105 s on the
graph before Dec 2's stricter rules), instead of 14 deploys with every Django step TEST. It doesn't rescue every stack: PostHog 1.10 and taiga-back
6.0 (70 and 30 components) still run out of budget and say so. The browser planner keeps the last-resort message.

**Spine first.** When even that finds no order of deploys in the budget, `plan_spine` plans the spine on its own: the
OS, runtimes, databases and frameworks (Django, Wagtail; Flask is a library in the catalog), the components older than
the graph (which only move in), and every component on another track. It then adds the spine's libraries back: those whose release in use declares what it runs on today
and whose newest declares the spine's end state, as one group (split in halves if the group doesn't fit), then the rest
one at a time while its 20 s last. What doesn't fit is set aside with the same `TEST (set aside)` note; a library none of
whose releases declares the end state is set aside without a trial. On 18F/calc (Django 1.11 and Python 3.6, 2019; 18
components, 27 pins): Django 1.11 → 5.2 and Python 3.6 → 3.12 in 30 deploys, with defusedxml (no release declares
Python 3.10+) and dj-database-url 0.4 (declares nothing, and 1.0 drops Python 3.6) set aside, in about a minute; before,
the 30 s budget ended with no Django or Python path at all. On the biggest stacks no library fits in the time left
(PostHog 1.10: 0 of 35; wger 2.0: 0 of 15; taiga-back 6.0: 0 of 24): the plan is the spine alone, with a note for each
library, and says so. That beats no plan, but it is the place where a longer budget (`--budget 180`) helps.

**Oversized lockstep steps.** A faster search can put many packages in one lockstep step. Each such step of 5 or more
moves that crosses a breaking release is split: one breaking product is held on its newest line before that release,
and the constraint solver that picks the end state finds a stack in between that keeps every edge. On greyli/bluelog,
Flask 1.1 → 2.3 with SQLAlchemy 1.4 → 2.0 and seven more in one deploy became Flask-SQLAlchemy 3.0 with Flask 2.3 on
SQLAlchemy 1.4, then SQLAlchemy 2.0 with Flask-SQLAlchemy 3.1. The shortest-plan search's own plans are left as they
are.

**At most 5 unrelated moves per deploy.** The merge pass stops at 5 moves, and a plain step with more (the faster
search's batch move on big tracks: 13 libraries in justdjango/django-react-ecommerce's first deploy) is cut into deploys
of up to 5, in order, each move joining a deploy only if the stack after it keeps every edge. A lockstep keeps the size
it needs. Development tools (pylint, isort, black, flake8, pytest, coverage, mypy, pre-commit, …) are set aside by name,
like requirements found only in development files, and no fix lowers a pin.

**Frameworks behind.** Flask's lines from 0.10 are in the graph, and Flask is a framework, as Django is: it anchors a
plan, and a spine-first plan takes what it requires (Werkzeug, Jinja2, itsdangerous, click) along. Flask has no
end-of-life dates (Pallets fixes only the latest feature line), so the goal doesn't push it; when the plan for the stack
as it is can only come from the last resort, the planner aims each framework left on an old line at its newest one and
searches again, with a budget of its own. cosmic-byte/flask-restplus-boilerplate: the extensions first, Flask-Script
replaced or removed, Flask 0.12 → 3.1 with its riders, then Python 3.12, in about 45 s.

**Replace or remove first.** A pin that alone keeps a step from installing is either raised in that step (uv finds a
release of it that installs) or, when no release does, gets one "Replace or remove X first" deploy before the step;
the steps after it are checked without it. 18F/calc pins cg-django-uaa 1.3.0, which requires Django < 2.1, and
django-uswds-forms 1.0.0 (Django < 2): two such deploys, where before every step from Django 2.0 on was BLOCKED (25
lines). A package in the graph with no release for the line the goal needs (Flask-Script, which Flask 2.0 breaks) is
planned around the same way. A pin is never lowered: when only an older release would install (postmanlabs/httpbin
v0.9.2 pins meinheld 0.6.1, which needs greenlet <0.5; unpinned, uv picks meinheld 0.5, and every release above the
pin keeps the cap), no release above the pin allows the step, so it gets the same deploy. Releases older than the
graph move in one UNVERIFIED deploy per ecosystem (calc: 3 deploys, not 11).

**A Python floor uv finds.** The graph has each release's own Python floor, not its dependencies' (inventree/InvenTree
0.2.0: django-mptt 0.22 says Python 3.9 and up, but needs django-js-asset 4, which needs 3.10). A step uv can't
resolve for that reason says which Python it needs; `lockstep verify` (and `check`) then records FAILS_WITH between
that release and each older Python, asks uv about the package's other lines too (0.20 and 0.21 need it as well), and
plans again before installing anything. InvenTree's django-mptt then stops at 0.19 until its Python step, where it had
been BLOCKED at step 12.

**A pair uv blocks.** The graph keeps one edge per pair of releases, for every Python, so a requirement that differs by
Python is read as its widest: elasticsearch 7.17.13 requires urllib3 below 2 on Python before 3.10 and below 3 after,
and the graph has them compatible. hjlarry/flask-shop's step 7 moved urllib3 to 2.2 at Python 3.8, and uv blocked it
and the 6 deploys after it. When uv names such a pair (`elasticsearch==7.17.13 depends on urllib3<2`), `verify` (and
`check`) records FAILS_WITH between that release and each release of the other the requirement excludes, and plans
again before installing anything: flask-shop's urllib3 then goes to 1.26.20, and no step is BLOCKED.

**A development tool the app loads.** Linters, test runners and debuggers are set aside by name (black, pytest,
django-debug-toolbar), except one the app's own code imports or a settings module names, outside tests and
development settings: vitorfs/colossus pins django-debug-toolbar 1.11 in `requirements/base.txt` and its `settings.py`
puts it in `INSTALLED_APPS` and `MIDDLEWARE`, so its plan moves it into the graph first and to 3.2.1 before Django 3.0
(1.11 imports `django.utils.six`, which 3.0 removed).

**A Python from the OS.** A Dockerfile on an Ubuntu or Debian image that installs `python3` (or `python3-pip`,
`python3-dev`) with apt runs the OS release's Python, whatever `runtime.txt` says for another host: httpbin's Python
3.6 comes with Ubuntu 18.04 and moves with each Ubuntu step (3.8, 3.10, 3.12), where the plan had moved Ubuntu to
24.04 with Python still at 3.6.

## The plan for priya-shop

`lockstep plan priya-shop --until 2027-12-01` (goal: nothing past end of life before 2027-12-01, no deprecated packages):

| # | Step | Flags | Why now (first reason; `lockstep plan -v` shows them all) |
|---|---|---|---|
| 1 | Pillow 8.4 → 10.4 | BREAKING, MAJOR | Must happen before step 12: Pillow 8.4.0 does not support Python 3.12. Why not Pillow 11.0.0: it does not support Python 3.8, which the stack runs at this step |
| 2 | Gunicorn 20.0.4 → 23.0, Celery 5.0 → 5.5, psycopg2-binary 2.8.6 → 2.9.10 | MAJOR | 3 independent bumps in one deploy: Must happen before step 7: Gunicorn 20.0.4 does not declare Python 3.10. Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step |
| 3 | Django REST framework 3.12 → 3.15.1 | BREAKING | The bridge: Must happen before step 4: Django REST framework 3.12.4 does not declare Django 4.0. Why not Django REST framework 3.15.2: it does not support Django 3.2, which the stack runs at this step. It crosses a breaking release (DRF 3.14 removed `serializers.NullBooleanField`), so it is a deploy of its own, flagged BREAKING with that note |
| 4 | Django 3.2 → 4.0 | BREAKING | Django 3.2 is past end of life (2024-04-01). Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone |
| 5 | Django 4.0 → 4.1 | BREAKING | Django 4.0 is past end of life (2023-04-01). Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone |
| 6 | Django 4.1 → 4.2 |  | Django 4.1 is past end of life (2023-12-01). Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone |
| 7 | **OS:** Ubuntu 20.04 → 22.04, PostgreSQL 12 → 14, Python 3.8 → 3.10 | BREAKING | Ubuntu 20.04 is past end of life (2025-05-31). Ubuntu upgrades go one LTS at a time, so Ubuntu 22.04 is a stepping stone |
| 8 | Django REST framework 3.15.1 → 3.16 |  | Must happen before step 10: Django REST framework 3.15.1 does not declare Django 5.1. Why not Django REST framework 3.17.2: it is a breaking release (DRF 3.17 removed its CoreAPI support), and the goal doesn't need it |
| 9 | Django 4.2 → 5.0 | BREAKING | Django 4.2 is past end of life (2026-04-07). Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone |
| 10 | Django 5.0 → 5.1 | BREAKING | Django 5.0 is past end of life (2025-04-02). Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone |
| 11 | Django 5.1 → 5.2 |  | Django 5.1 is past end of life (2025-12-03) |
| 12 | **OS:** Ubuntu 22.04 → 24.04, PostgreSQL 14 → 16, Python 3.10 → 3.12 | BREAKING | Ubuntu 22.04 reaches end of life on 2027-06-01, before your goal date 2027-12-01 |
| 13 | Replace node-sass 4 → Dart Sass (sass) 1.99 |  | Node Sass is deprecated (npm deprecation notice and README). Dart Sass, the `sass` package, is the drop-in replacement |
| 14 | Node.js 14 → 24 |  | Node.js 14 is past end of life (2023-04-30). The step also installs webpack 4.47.0 (`do: move to Node.js 24; npm install webpack@4.47.0`): webpack 4 before 4.47.0 fails on Node.js 17 and later, and 4.47.0 runs on 18 and later |

## How the planner works

Relate finds what is possible, Python orders it, and Relate proves every step. The subgraph queries (below) and the
whole-graph queries (`why`, bridge releases, `traps`) are Cypher in Relate. The order of deploys is an A* search in
Python, because Cypher has no heuristic search and the orders are too many to enumerate in a query: a path query can
find a release that bridges two others, not the shortest sequence of whole-stack states. Each saved step is then
checked in Relate, independently of the planner: `lockstep prove <stack>` runs one Cypher query per step that checks
every `REQUIRES` edge between the step's releases against a `COMPATIBLE_WITH` edge ([the query](cypher.md#prove-a-plan));
CI runs it on the six example plans, and the explorer runs the same check live on each step.

1. One Cypher query per relationship type pulls the compatibility subgraph around the stack's products out of Relate.
2. A small constraint search picks the end state. The OS, runtimes, databases and frameworks take the smallest jump
   that is supported on the goal date, and every pair of releases in the end state must be compatible. A library takes
   the newest release of its own major that is declared with that end state, and a newer major only when its own has
   none (searx's lxml 4.6 goes to 4.9, declared with Python 3.12, not to 6.2, which its code can't import; Pillow 8.4
   has no 8.x for Python 3.12, so it crosses); the search then keeps it within that major.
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
   oldest release that fits the rest of the stack, flagged UNVERIFIED, and every later step is checked. A package
   newer than the graph (mealie at HEAD pins openai 3.62.2; the graph's newest openai is 3) is left as it is, and the
   steps that move its partners are flagged UNVERIFIED; `check` says how far the graph's data runs, and `lockstep
   fetch && lockstep build` refreshes it (optional). An OS or runtime newer than the graph still stops the plan.
9. Products that share no edges (the Python server and the Node.js frontend build) are planned as separate tracks.
   When the exact search runs out of its budget (stacks with a dozen libraries that can move in any order), a weighted
   search (A* with the heuristic counted three, then eight times) finds a plan. Lockstep and TEST moves are weighted
   the same, so it still avoids them, and the plan says a shorter one may exist. `UNDECLARED` edges are used only
   between the products the end state needs them for.
10. Each step is explained by replaying the plan: if this release had stayed, which later step would have broken which
   edge? And for a library that stops short of its newest release: which edge rules out the next one? For a database
   that stops short of its end release: which later step's stack doesn't declare it?
11. `--save` writes the plan into the graph as `Step` nodes. `lockstep done` marks a step done (in order, unless
   `--force`) and moves the stack's `USES` edges.

**Release lines and their parts.** A `Release` node is a release line (Django 4.2, Pillow 12.3), described by its
latest patch. When a later patch *drops* support that an earlier patch declared, the line is split, and each part is
named after its last patch. DRF 3.15 becomes `3.15.1` (Django 3.0–5.0) and `3.15.2` (Django 4.2–5.0); psycopg2-binary
2.9 becomes five parts as its wheels drop old Pythons. A version pinned in a project resolves to the part that contains it.

Example of point 6, from the real `wagtail/bakerydemo` (2021): django-storages has no release that declares Django 5.2,
because its newest release, 1.14.6, declares Django up to 5.1. So that plan marks the Django 5.1 → 5.2 step *"TEST:
django-storages 1.14.6 does not declare Django 5.2 … but its requirements allow it"*. It is also 38 steps long, because
Wagtail goes one feature release at a time from 2.13 to 7.4 (and no Wagtail release is supported until the goal date,
which the plan says), and PostgreSQL moves in steps: 9.6 → 10 before Django 4.0, 10 → 11 before Django 4.1, 11 → 16
before Django 4.2. Each Django release's docs name the PostgreSQL versions it supports ("PostgreSQL 10 and higher",
counted for the releases out by that Django release's end of life), so the database moves up with Django instead of
jumping to 16 under Django releases that never declared it. Steps 12 and 16 say so: *"Why not PostgreSQL 16 now:
Django 4.0.10, which the stack runs at step 14, doesn't declare it (PostgreSQL 10 and higher, written when PostgreSQL 15
was the newest; evidence: django-docs)"*.

## Evidence levels

Every `COMPATIBLE_WITH` edge says how it is known:

| evidence | meaning |
|---|---|
| `wheel` | PyPI has a CPython wheel for that Python version (binary packages: no wheel, no install) |
| `classifier` | the package declares `Programming Language :: Python :: 3.x` / `Framework :: Django :: x.y` |
| `requires_python`, `requires_dist` | the release metadata's version specifiers |
| `engines` | npm `engines.node` |
| `django-docs` | the Django release's database notes ("Django supports PostgreSQL 14 and higher", "… MySQL 8.0.11 and higher"), for the database releases out by that Django release's end of life: a floor with no ceiling counts like a bare `>=` |
| `readme-matrix`, `issue-tracker` | curated, cited facts the registries get wrong |
| `breaking` (a property on the first release of a line) | the release changes an API; steps that cross it are flagged BREAKING with its migration notes |
| `UNDECLARED` (a separate edge type) | the package's requirements allow the release, but its classifiers stop earlier. Used only when nothing declared works, and always flagged |

Pairs that already run together in your stack count as compatible even if no edge vouches for them;
`lockstep status` lists them.
