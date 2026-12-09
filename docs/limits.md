# What to expect on repos it hasn't seen

The example stacks are planned in full and proven in CI. Your repo gets a rougher plan, and the plan says where. This page is the detail behind the README's short version: run time, what is planned, how the scan reads what it can't see, what verify checks, and the known limits. What the claim and crash sweeps measured, repo by repo: [Try it on other repos](try-other-repos.md).

- **Run time.** `check` took from half a minute to about 11 minutes on the 30 cold repos of the Dec 3 crash sweep, and a median of 113 s (37 s to 554 s) on the 22 finished runs
  of the Dec 9 claim sweep (a 2-core machine; the heaviest repo didn't finish: the memory guard stopped it). Planning
  has a 30 s budget: on most of that sweep's repos its first search found the plan; on the others it ran out, and
  `check` searched again for up to 180 s, and on the biggest then planned the spine first, so the plan alone can take
  3 to 4 minutes (SamR1/FitTrackee: about 3.5 min). The budgets count work as a quiet 2-core machine does it, so on a
  busy machine planning takes longer in wall-clock time, and `check` prints no plan until it is done. When its output goes
  to a file or a CI log, `check` writes a line to stderr about every 10 s, what is running and for how long, so a run
  that is stopped leaves a trace. Then each step takes a few seconds to a minute to install and import. It
  starts no new install after 10 minutes (`--time-limit`) and reports the steps checked so far; the plan itself is
  printed before the installs start. The limit doesn't cut planning short: on the biggest stacks the plan alone
  takes longer (getredash/redash, 54 components: 843 s in all in the Dec 7 crash sweep, so no step was installed),
  and the `Limit:` line says so.
- **What is planned.** The packages the graph covers, about half of a real repo's pins. The others stay at your pins
  and are checked at each step from their own PyPI metadata and by uv. Development tools (pylint, black, pytest, and npm's ESLint, Prettier, Jest, …)
  are set aside by name. A deploy moves at most 5 unrelated packages; a lockstep takes what it needs. A range with an
  upper bound (`Django>=2.1,<2.3`) is read as pip installs it, at the newest line it allows (2.2); one with none
  (`requests>=2.20`) at its lower bound, since the newest is today's release, and held there: step 1's `do:` line pins
  that line's newest patch until a step moves it, and verify installs it, since pip would install today's release. The
  scan says which it assumed.
- **No Python named.** When no file names a Python (runtime.txt, .python-version, a Dockerfile, pyproject.toml), the
  scan assumes the newest one every pinned package runs on that was out by the date of the commit scanned, and says
  so: Python 3.9 for a repo committed in August 2021, not 3.15. Set it with `--set python=<version>` if you ran another.
- **When the search runs out.** A big stack can outgrow the 30 s search (a budget of planning work: up to 30 s on a
  2-core machine, longer on a slower one). `check` then searches once more for up to
  180 s when its time limit leaves room (TabbycatDebate/tabbycat: Django alone after 30 s; the DRF 3.15.1 and Channels
  3.0.5 bridges after the longer search), and otherwise prints the `--budget` to try. The plan says so and plans the spine first
  (OS, runtimes, databases, Django or Flask, and what they require), adding back the libraries that fit and setting the
  rest aside, each with a note naming the release that runs with the end state. On the biggest stacks (PostHog) that is
  the spine alone. When no strict order exists at all, the last resort allows undeclared support and flags each such
  step TEST; for Flask, the planner first tries aiming it at its newest line.
- **When something won't install.** A pin with no release for a step becomes one "replace or remove X first" deploy
  (or "replace X with Y", when the graph knows the successor); a pin a newer release fixes is raised, never lowered,
  and one only an older release would free (httpbin's meinheld) is replaced or removed too. A step uv can't install
  because what it moves needs a newer Python (InvenTree's django-mptt 0.22, through django-js-asset 4), or because one
  package's own requirement excludes the release the plan moved another to (flask-shop's elasticsearch 7.17 caps urllib3
  below 2 on Python before 3.10), is planned again by `verify` and `check` with that fact in the graph
  ([planner](planner.md)).
- **What verify checks.** It installs each step and imports every package. For Django, each app's models, urls and
  views in a minimal project, and Django's system checks on it, then your own project: the settings module your `manage.py` or deploy files name
  (`wsgi.py`, Dockerfile, docker-compose, Procfile, `app.json`), else the one it finds (it says so; name another with
  `--settings <module>`), `django.setup()`, its urls, Django's system checks
  (what `manage.py check --settings=<module>` runs: admin classes, fields, urls), every app's template tags, every
  migration module (as `migrate` imports them, with no database: vitorfs/parsifal's migration imports
  `django.utils.timezone.utc`, gone in Django 5.0, where `manage.py check` passed) and every other module of your own
  apps, tests aside. No database is migrated and no page is rendered: a template that fails only when rendered
  (crispy-forms 2.0's removed template packs) is the badge's to warn about, not verify's to catch. If it
  can't start your app, the summary says so first. For Flask, it starts your app: it fetches your repo's code (or copies the scanned
  directory), imports the module your Procfile, Dockerfile or `.flaskenv` names (else `app.py`, `wsgi.py` and the
  like; name another with `--app <module:object>`, as `--settings` names a Django settings module: searx's app is
  `searx/webapp.py:app`, which only its `uwsgi.ini` starts), calls `create_app()`, counts the routes, on SQLite runs `db.create_all()` in a scratch file, and imports
  every module of the app's package (tests aside), not only what creating the app reaches. So your app's
  code runs in the throwaway venv, with the variables of your `.env.example` (if you have one, as a Dockerfile that copies it in as `.env` gives them), then `SECRET_KEY`, production mode and a scratch SQLite `DATABASE_URL` set over them: run it on code you trust.
  Your current stack comes first: what it fails on is reported as failing on this machine too, with its current pins
  (not caused by this plan), with the error and, when the error points at this machine, the likely cause (a
  time-zone name this machine's database lacks, as 18F/tock's US/Eastern on Ubuntu 24.04 without tzdata-legacy, or a
  C library it doesn't have). When verify
  can't install it here (a resolve or build failure on this machine), the summary starts "verify could not run here",
  with the reason, never as your stack's failure. A package that can't be built on your machine, an optional part of a
  package that needs what the package doesn't install (django-extensions' MongoDB app), a slow install, or an app that
  needs your settings or database server is "not checked", never a pass. A server-only module such as `uwsgi` can't be imported outside its server, so a
  step that needs it stays unverified. It doesn't run your tests. uv has no download of Python 3.6
  or 3.7 for any platform (its oldest is 3.8), so steps on those can't be verified unless one is installed.
- **Only the breaking releases in the graph are badged.** A step is BREAKING when it crosses a release in
  `data/curated/breaking.yml`, each with its source: every Django release that removes APIs (each x.0 and x.1; an LTS
  removes nothing), and the releases listed for other packages. Other packages' minor releases can also remove
  deprecated API, and a step that crosses one isn't badged for it; `check` calls a step safe only where the app started.
- **A package a step stops installing isn't badged.** When a step's new releases stop pulling in a package your app
  imports (Requests 2.26 no longer installs chardet, which calibre-web imports), the step gets no badge for it, and
  verify catches it only if it starts the app there. Where it can't, `check` lists the step as unverified, not safe.
- **JavaScript apps get less.** The plan moves what has an end of life (Node.js, and tools that need a newer one);
  React or Redux majors without one are listed under "Not planned". Set Node.js with `--set nodejs=<version>` if the scan
  can't find it. verify checks Python packages only. Packages only your lock file pins (webpack under
  @vue/cli-service) aren't planned, but a known Node.js break of theirs (webpack, react-scripts, node-sass) flags the
  Node.js step TEST, with what to update.

## Known limits
- Django plugins pinned in 2019 (django-countries 5.3, formtools 2.1, django-storages, easy-thumbnails, leaflet, suit:
  DjangoGirls/djangogirls) stay at those pins when their releases declare nothing about Django, and `django.setup()`
  then fails at the Django 3.0 step (`django.utils.six`). verify reports it; the plan doesn't yet move them, and
  `--budget 180` only sets them aside.
- A package whose metadata names nothing of what it fails with (django-compressor 2.4 and Django 4.0; alembic 0.9,
  flask-bcrypt 0.7: old sdists) has no edge to record the failure on. When another of its releases declares the
  release it failed with (compressor 4.0 declares Django 4.0), verify records the observed requirement with the
  failure, and the next round moves the package first; when none does, the plan can't route around it, and verify
  says so.
- Optional dependencies (`optional-requirements.txt`, extras in `setup.cfg`, `setup.py` or `pyproject.toml`) aren't
  planned or verified. The scan names what they add, and `check` prints it on a "Not read:" line: calibre-web's hid
  Flask-Dance, the reason for its SQLAlchemy <1.4 cap. `setup.py` is read as code, never run: its `install_requires`
  counts when it is a list, and one built in code goes on that line too.
- A release line is read from its newest patch, unless a later patch drops a Python: where its metadata doesn't say
  so, an old pin's Python floor reads too high (filelock 3.0.12, 2019, is read as filelock 3.32.7's Python 3.10+).
  Where no Python runs every pin, the scan assumes the one the most pins run on, and names the pins that don't
  (briancappello/flask-react-spa: "not on it: filelock 3 (3.10–3.15)").
- Planning is a Python search over a subgraph pulled from Relate (`lockstep prove` then checks every saved step in
  Relate); the browser explorer holds a subset of the graph.
