# Lockstep

**The upgrade order your stack can actually take, and the Relate graph path that explains every step.**

Dependabot and the pip/npm resolvers pick an end state. Lockstep plans the path, **the order of deploys in which every
stack in between still works**, and the Relate graph explains each step.

| [![Demo video, 1 min 52 s, narrated: click to watch](docs/img/video-thumb.png)](video/demo.mp4) | [![The explorer: click a step, see the graph behind it](docs/img/explorer.gif)](https://wanxinwanxin.github.io/lockstep/?step=2) |
|---|---|

## In one minute

**What it does.** Point it at a project (a folder, or `owner/repo` on GitHub). It reads the versions you run, plans
the fewest deploys to supported releases, and says what each deploy rests on: pairs the packages declare compatible,
or a badge (BREAKING, MAJOR, TEST, UNVERIFIED, BLOCKED) saying what to test. `check` then installs and imports each
deploy and starts your app there.

**Three commands** (no keys, no server; Python 3.10+; `check` takes up to about 1.1 GB of memory and leaves a
package cache you can delete: [where](#where-the-data-lives)):

```bash
git clone --depth 1 https://github.com/wanxinwanxin/lockstep && cd lockstep && python3 -m venv .venv && .venv/bin/pip install -e .
```

| Command | What you get |
|---|---|
| `.venv/bin/lockstep plan priya-shop --until 2027-12-01` | 13 deploys for a 2020 Django app, each with a `do:` line |
| `.venv/bin/lockstep prove priya-shop` | Relate checks every saved step, one Cypher query each (130 edges, none unmet) |
| `.venv/bin/lockstep check owner/repo` | your repo: scan, plan, install and import each deploy, start your app ([what to expect](#what-to-expect-on-repos-it-hasnt-seen)) |

Or no install at all: [the explorer](https://wanxinwanxin.github.io/lockstep/?step=2) runs Relate in your tab (click
**Ask the graph**). The judging checklist: [For judges](#for-judges).

**Headline numbers.**
- **71 of 71**: CI deploys every planned stack of four real repos and runs the app ([evidence](#evidence)).
- **0 false claims among the 38 deploys it left without a badge**, of 220 on 20 repos nobody tuned on (the ninth claim
  sweep, Dec 6): verify started the app at 16 of them (**safe**), and none failed for a cause the plan brought. The
  other 182 carry a badge: test them ([what to expect](#what-to-expect-on-repos-it-hasnt-seen)).
- **0 of 104** stacks unresolvable when Claude Code planned with Lockstep, against 4 of 69 without
  ([agent eval](experiments/agent-eval/RESULTS.md)).

## Use case

An app that went live in 2020 and was never upgraded runs on releases past end of life: Ubuntu 20.04, Python 3.8,
Django 3.2, PostgreSQL 12, Node.js 14. Its maintainer, or the coding agent they hand the job to, knows the target
versions. The hard part is the **order**, and the releases to pass through:

- Django 5.2 needs Python 3.10+ and PostgreSQL 14+, which this server takes from Ubuntu: the OS has to move first, one
  LTS at a time, and the packages that don't declare the new Python have to move before it.
- Django's docs recommend each feature release in turn: 3.2 → 4.0 → 4.1 → 4.2 → 5.0 → 5.1 → 5.2.
- DRF 3.15.**2** requires Django 4.2+, but 3.15.**1** runs on Django 3.2 *and* 4.2, so it is the bridge. Upgrade DRF
  to "latest" first and the deploy breaks; upgrade Django first and DRF 3.12 breaks.
- webpack 4 before 4.47.0 breaks on Node.js 17+, and 4.47.0 runs on 18+ (its `engines` field says neither; the webpack
  issue tracker and release notes do). A 2020 install has 4.44, so the step that moves Node.js installs 4.47.0 too.

A coding agent usually discovers these one failed `pip install` at a time. Lockstep answers up front: the fewest
deploys, each explained by the graph edges that force it ("requires", "compatible with", "ships", "next release",
"replaced by", "fails with"), each edge carrying its evidence and source URL.

### What a plan tells you

[![The DRF 3.15.1 bridge as Lockstep draws it: the step moves DRF to 3.15.1, which runs with Python 3.8 and Django 3.2; DRF 3.12 and DRF 3.15.2 are ruled out](docs/img/bridge-graph.png)](https://wanxinwanxin.github.io/lockstep/?step=2)

*Step 2 of the example plan, drawn from the graph (one of four independent bumps in that deploy; the explorer draws each
in turn). DRF 3.15.1 is the bridge: it runs with Django 3.2 and with the next
Django releases. DRF 3.15.2 is ruled out (it dropped Django 3.2), and so is staying on DRF 3.12 (it doesn't support
Django 4.0).*

**Each step says what it rests on.** It is *declared compatible* (every pair it changes is vouched for by the
packages' metadata or a cited curated fact) or flagged with a badge: **BREAKING** (an API-changing release, with its
migration notes), **MAJOR** (a new major version with no notes), **TEST** (support nobody declared), **UNVERIFIED**
(older than the graph), **BLOCKED** (uv can't install it). **LOCKSTEP** is a label, not a badge: the step's packages
must change in one deploy, which is an order, not a risk. Declared is the packages' word, not a proof: a requirement
with no upper bound counts only for the majors that existed when it was written (Django's docs, "PostgreSQL 10 and
higher", only for the PostgreSQL releases out while that Django release was supported), and known breaks are curated
facts with sources.
Three checks go past the graph:

- **Your other pins.** A step raises a pin it needs raised (Django 4.2 needs `sqlparse>=0.3.1`), and pins what its
  releases need but you leave floating when pip would install a line the graph knows fails with them (Werkzeug 2.3
  with Flask 2.0, not 3.0); every pin a step installs is checked there, at the version installed there: pins outside the graph by
  their own PyPI metadata, components the plan set aside by their graph edges; a lock file's indirect pins are planned
  too. For a pin outside the graph, a range with no upper bound (`SQLAlchemy>=1.0`), or no requirement at all in an
  old source release's metadata, doesn't vouch for a breaking release that came out after the pin did: the step that
  crosses that release says TEST and names the pin.
  Requirements installed from source stay in: `-e .` (your project itself, which plugins may require) and git URLs;
  a git requirement has no PyPI metadata, so it is listed as not checked where a step moves what it needs.
- **A resolver.** `uv pip compile` finds a version for every pin at every step, or the step is **BLOCKED**, naming the
  pin. That rules out conflicting pins only: nothing is installed.
- **An install-and-import check, `lockstep verify <stack>`** (minutes, so its own command): each step installed in a
  throwaway venv by uv and every pinned package imported. A failure between two releases in the graph becomes a
  `FAILS_WITH` fact with its traceback, and the plan is made again around it.

Each step gives one `do:` line with the exact requirement lines to change (`do: pin django==4.2.30 sqlparse>=0.3.1`).
Examples and definitions: [How Lockstep plans](docs/planner.md#step-flags).

### Evidence

- **Proof by installing** ([results](proof/RESULTS.md)): CI deploys every planned stack of four real repos, each in its
  own job on the official `python:<version>` image with a `postgres:<version>` service, and runs it: **71 of 71**. They
  are 13 runs of testdrivenio/django-on-docker's own 2020 app (checks, migrations, two pages); 39 fresh sites from each
  Wagtail's own template, with wagtail/bakerydemo's planned pins (its own 2021 code, run separately, breaks at the 3
  steps the plan flags BREAKING); and 12 and 7 runs of two Flask apps' own code (MLH's starter, home page; greyli/albumy,
  `create_app()` and three pages).
- **Agent eval** ([protocol, results, transcripts](experiments/agent-eval/RESULTS.md)): Claude Code (Sonnet) planned the
  upgrade of 6 old projects with and without Lockstep; a script with no LLM checked every intermediate stack. Without:
  4 of 69 stacks don't resolve with `uv pip compile` and 29 Django or Wagtail feature releases are skipped. With: 0 of
  104 and 0. Plans today's graph passes (the goal met, every pair at every step declared compatible in it): 1 of 6
  without, 4 of 6 with.
- **Coverage** ([coverage](docs/coverage.md)): the graph plans 47% of the packages 12 real repos pin, 44% on 6 it
  wasn't tuned on; the rest stay at your pins and are checked at each step.

How these numbers moved, run by run: [history](docs/history.md).

## How it uses Relate

- **Who does what.** Relate finds what is possible: one Cypher query per relationship type pulls the compatibility
  subgraph around the stack, and `why`, bridge releases and `traps` are queries over the whole graph. Python orders it:
  an A* search over stack states, because Cypher has no heuristic search and the deploy orders are too many to
  enumerate in a query. Relate proves every step: `lockstep prove priya-shop` rebuilds the stack after each saved step
  from its `Step` nodes and runs one Cypher query per step, which checks every `REQUIRES` edge between the step's
  releases against a `COMPATIBLE_WITH` edge ([the query](docs/cypher.md#prove-a-plan)). CI runs it on the six example
  plans (1,094 edges over 88 steps, none unmet), and the explorer runs the same check live on each step.
- **Mode:** directory, using Relate's **markdown-vault** snapshot codec (`data/store/`). Every node is a markdown file
  and every relationship is a wikilink in its frontmatter.
- **Why this mode:**
  - The graph *is* a dataset of claims ("Django 5.2 supports PostgreSQL 14+, says the Django documentation"). In a
    markdown vault each claim is a readable line in a file, with its source URL next to it.
  - You can inspect the store on GitHub without installing anything, e.g. [`data/store/Release/django-3.2.md`](data/store/Release/django-3.2.md).
  - You can review it in a pull request. Correcting a compatibility fact is a one-line PR.
  - A saved plan is also browsable: each step is a node whose `BECAUSE` links point at the releases that force it, e.g.
    the step with the DRF bridge [`data/store/Step/priya-shop-plan-2.md`](data/store/Step/priya-shop-plan-2.md).
  - A directory, unlike `:memory:`, persists. Plans and progress (`lockstep done`) survive between agent sessions.
- **What the graph models:**

  | Node | What it is |
  |---|---|
  | `Product` | 300 products: Ubuntu, Debian, Python, Node.js, PostgreSQL, MySQL, MariaDB, Django, and 292 PyPI/npm packages picked by rule from what real apps pin, including the 100 most-downloaded Django and Flask plugins ([coverage](docs/coverage.md)). 4,301 releases, 63,589 `COMPATIBLE_WITH`, 30,926 `UNDECLARED` and 86 `FAILS_WITH` edges (`FAILS_WITH`: pairs that failed to import when installed together). Requirements come from PyPI's JSON API, or from the wheel's own METADATA where the API shows none. The browser explorer loads a subset, the 46 core products and the example stacks (807 releases, 8,606 `COMPATIBLE_WITH`), so it opens in about 4 s on a quiet machine (five cold loads from GitHub Pages on Dec 3, load 1 on a 2-core VM: 3.3–4.5 s, median 3.8 s; 6–7 s on a busy machine); the CLI and MCP use the whole graph |
  | `Release` | one release line (Django 4.2, Python 3.12, Ubuntu 24.04, webpack 5 …), with release date, end-of-life date, latest patch |
  | `Stack` | an application: the releases it `USES`, and whether each comes from the OS packages or is installed by the app |
  | `Plan`, `Step` | a saved upgrade plan; each step `MOVES` releases forward, `BECAUSE` of other releases, `THEN` the next step |

  | Relationship | Meaning | Source |
  |---|---|---|
  | `(Release)-[:REQUIRES {spec, evidence, source}]->(Product)` | a release declares a constraint on a product (evidence `none`: it says nothing about Python or Node.js, so each pair is `UNDECLARED`) | PyPI wheels, classifiers, `requires_python`, `requires_dist`; npm `engines`; Django docs |
  | `(Release)-[:COMPATIBLE_WITH {evidence, source}]->(Release)` | the constraint holds for that concrete release | derived from the line above |
  | `(OS Release)-[:SHIPS {package}]->(Release)` | Ubuntu 22.04 ships Python 3.10, PostgreSQL 14, MySQL 8.0 and MariaDB 10.6 | Launchpad, sources.debian.org |
  | `(Release)-[:NEXT]->(Release)` | the next release line of the same product | endoflife.date, registries |
  | `(Product)-[:REPLACED_BY]->(Product)` | node-sass → sass, flask-restplus → flask-restx, django-rest-auth → dj-rest-auth, PyCrypto → PyCryptodome: each unmaintained, each with a cited successor | npm, project README, PyPI |
  | `(Release)-[:UNDECLARED {declared, source}]->(Release)` | nothing rules the pair out, and nothing declares it: newer than anything the release's classifiers declare, or the release says nothing at all (no `requires_python`, classifiers or wheels; no `engines`). A step that needs one says TEST | PyPI and npm metadata |
  | `(Stack)-[:USES {provided_by}]->(Release)` | what an app runs on | `lockstep scan` |

## Setup and run

Built and tested with Relate 1.5.0 (pinned).

Prerequisites: Python 3.10+ and git. No API keys, no LLM, no server: the graph is in the repo, and planning works
offline. Online, `lockstep plan` also checks each step against your own pins (PyPI metadata and `uv pip compile`,
installed with the package); offline, or with `--no-check`, it says those checks didn't run.

```bash
git clone --depth 1 https://github.com/wanxinwanxin/lockstep && cd lockstep   # about 100 MB; the full history is over 200 MB
python3 -m venv .venv && .venv/bin/pip install -e .     # installs relate-db 1.5.0 (Relate's Python package, pinned)

.venv/bin/lockstep stacks                                # six example stacks are in the store
.venv/bin/lockstep status priya-shop                     # what is past end of life
.venv/bin/lockstep why priya-shop django=5.2             # what blocks Django 5.2, and what would unblock it
.venv/bin/lockstep plan priya-shop --until 2027-12-01 -v # the order, with reasons and what the packages declare
```

First result: a 13-step plan, each step explained ([in full](docs/planner.md#the-plan-for-priya-shop)). These commands
don't change any file.

On your own project (a directory, or any public GitHub repo at a ref), in one command that leaves the store as it is:

```bash
.venv/bin/lockstep check owner/repo        # scan, plan, install and import each step; a short summary
```

`testdrivenio/flask-on-docker@957eb97a1c` takes about 2 min the first time (uv fills its cache) and about a minute
after: steps 1–3 fail the way the app already fails today (Flask 1.1.1 pinned, Werkzeug not), and at steps 4–6 its app
starts (from `services/web`). Step 6, with no badge, is the one it calls safe; steps 1–2 have no badge either, but the
app didn't start there, so it calls them unverified ([its output](docs/planner.md#installed-and-imported-lockstep-verify)). Add `--set nodejs=14` when it
can't find your Node.js.

Or step by step, writing to a scratch copy of the store so the committed `data/store` stays as it is (if you write to
`data/store` itself, `git checkout data/store && git clean -fd data/store` undoes it: Relate's write-ahead log is a new
file):

```bash
cp -r data/store /tmp/lockstep-store && export LOCKSTEP_STORE=/tmp/lockstep-store
.venv/bin/lockstep scan testdrivenio/django-on-docker@19554beaf1 --name dod --save   # a real Django repo, June 2020
.venv/bin/lockstep plan dod --until 2027-12-01 --save
.venv/bin/lockstep steps dod
.venv/bin/lockstep done dod 1        # after step 1 is deployed and tested
```

Scanning GitHub uses its API (60 requests an hour without a token; set `GITHUB_TOKEN` for more). Past that limit, it
reads the same files from the repository's archive, and says so.

**Tuning a scan.** A `lockstep.yml` in the project folder overrides what the scan reads: `exclude:` leaves packages out
of the plan (transitive pins from pip-compile, tools you don't deploy), `components:` sets a version the scan couldn't
find, and `name:` names the stack. On a GitHub repo, `--exclude` does the same as `exclude:` and `--set` as
`components:` (`lockstep check 18F/calc --exclude eslint,jest,typescript`, `lockstep check owner/repo --set nodejs=14`).

```yaml
name: calc
components:
  python: "3.6"
  ubuntu: {cycle: "20.04", provided_by: os}
exclude: [eslint, jest, typescript]
```

### What to expect on repos it hasn't seen

The example stacks are planned in full and proven in CI. Your repo gets a rougher plan, and the plan says where.
[Thirty public repos from 2017–2021](docs/try-other-repos.md#crash-sweep), checked cold, show the range. `check` calls
a deploy **safe** only when it has no badge and verify installed it, imported every package and started your app
there; a deploy with no badge where verify couldn't start the app is listed as **unverified**, and any badge (MAJOR
too) means test it. On 20 more repos nobody tuned on (the ninth claim sweep, Dec 6), the plan put no badge on 38 of
220 deploys: verify started the app at 16 (**safe**), none failed for a cause the plan brought (**0 false claims**),
10 fail the way an earlier flagged deploy already did, and 12 are unverified: on Python 3.6–3.7, which uv has no
download of and this machine doesn't have (3), where the stack as it is already fails or doesn't install here (2), or
where this machine can't build or install a pin in time (7). The other 182 carry a badge, mostly TEST. Starting the
app isn't running its tests: a reviewer who ran one repo's tests found a break at a MAJOR deploy where the app starts,
which is what MAJOR warns about. Six repos other people chose, all of them tuned on since, are reported apart, from
the seventh run (Dec 5): 0 false claims among their 11 deploys with no badge, 3 safe and 4 unverified ([claim
sweep](docs/try-other-repos.md#claim-sweep)).

- **Run time.** `check` took from half a minute to about 11 minutes on the 30 cold repos (a 2-core machine). Planning
  takes from a few seconds to 30 s on most repos; on a big one it takes minutes: when the 30 s search runs out,
  `check` searches again for up to 180 s and then plans the spine first, so the plan alone can take 3 to 4 minutes
  (SamR1/FitTrackee: about 3.5 min). Then each step takes a few seconds to a minute to install and import. It
  starts no new install after 10 minutes (`--time-limit`) and reports the steps checked so far; the plan itself is
  printed before the installs start. The limit doesn't cut planning short: on the biggest stacks the plan alone
  takes longer (getredash/redash, 54 components: 843 s in all in the Dec 7 crash sweep, so no step was installed),
  and the `Limit:` line says so.
- **What is planned.** The packages the graph covers, about half of a real repo's pins. The others stay at your pins
  and are checked at each step from their own PyPI metadata and by uv. Development tools (pylint, black, pytest, and npm's ESLint, Prettier, Jest, …)
  are set aside by name. A deploy moves at most 5 unrelated packages; a lockstep takes what it needs. A range with an
  upper bound (`Django>=2.1,<2.3`) is read as pip installs it, at the newest line it allows (2.2); one with none
  (`requests>=2.20`) at its lower bound, since the newest is today's release. The scan says which it assumed.
- **No Python named.** When no file names a Python (runtime.txt, .python-version, a Dockerfile, pyproject.toml), the
  scan assumes the newest one every pinned package runs on that was out by the date of the commit scanned, and says
  so: Python 3.9 for a repo committed in August 2021, not 3.15. Set it with `--set python=<version>` if you ran another.
- **When the search runs out.** A big stack can outgrow the 30 s search. `check` then searches once more for up to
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
  ([planner](docs/planner.md)).
- **What verify checks.** It installs each step and imports every package. For Django, each app's models, urls and
  views in a minimal project, and Django's system checks on it, then your own project: the settings module your `manage.py` or deploy files name
  (`wsgi.py`, Dockerfile, docker-compose, Procfile, `app.json`), else the one it finds (it says so; name another with
  `--settings <module>`), `django.setup()`, its urls, Django's system checks
  (what `manage.py check --settings=<module>` runs: admin classes, fields, urls) and every app's template tags. If it
  can't start your app, the summary says so first. For Flask, it starts your app: it fetches your repo's code (or copies the scanned
  directory), imports the module your Procfile, Dockerfile or `.flaskenv` names (else `app.py`, `wsgi.py` and the
  like), calls `create_app()`, counts the routes, and on SQLite runs `db.create_all()` in a scratch file. So your app's
  code runs in the throwaway venv, with the variables of your `.env.example` (if you have one, as a Dockerfile that copies it in as `.env` gives them), then `SECRET_KEY`, production mode and a scratch SQLite `DATABASE_URL` set over them: run it on code you trust.
  Your current stack comes first: what it already fails on is reported as "not caused by this plan". When verify
  can't install it here (a resolve or build failure on this machine), the summary starts "verify could not run here",
  with the reason, never as your stack's failure. A package that can't be built on your machine, an optional part of a
  package that needs what the package doesn't install (django-extensions' MongoDB app), a slow install, or an app that
  needs your settings or database server is "not checked", never a pass. It doesn't run your tests. uv has no download of Python 3.6
  or 3.7 for any platform (its oldest is 3.8), so steps on those can't be verified unless one is installed.
- **A package a step stops installing isn't badged.** When a step's new releases stop pulling in a package your app
  imports (Requests 2.26 no longer installs chardet, which calibre-web imports), the step gets no badge for it, and
  verify catches it only if it starts the app there. Where it can't, `check` lists the step as unverified, not safe.
- **JavaScript apps get less.** The plan moves what has an end of life (Node.js, and tools that need a newer one);
  React or Redux majors without one are listed under "Not planned". Set Node.js with `--set nodejs=<version>` if the scan
  can't find it. verify checks Python packages only. Packages only your lock file pins (webpack under
  @vue/cli-service) aren't planned, but a known Node.js break of theirs (webpack, react-scripts, node-sass) flags the
  Node.js step TEST, with what to update.

**Known limits.**
- Django plugins pinned in 2019 (django-countries 5.3, formtools 2.1, django-storages, easy-thumbnails, leaflet, suit:
  DjangoGirls/djangogirls) stay at those pins when their releases declare nothing about Django, and `django.setup()`
  then fails at the Django 3.0 step (`django.utils.six`). verify reports it; the plan doesn't yet move them, and
  `--budget 180` only sets them aside.
- A package whose metadata declares no requirements (alembic 0.9, flask-bcrypt 0.7: old sdists) can't be planned
  around when it fails: there is no edge to record the failure on. verify says so.
- Optional dependencies (`optional-requirements.txt`, extras in `setup.cfg`, `setup.py` or `pyproject.toml`) aren't
  planned or verified. The scan names what they add, and `check` prints it on a "Not read:" line: calibre-web's hid
  Flask-Dance, the reason for its SQLAlchemy <1.4 cap. `setup.py` is read as code, never run: its `install_requires`
  counts when it is a list, and one built in code goes on that line too.
- Planning is a Python search over a subgraph pulled from Relate (`lockstep prove` then checks every saved step in
  Relate); the browser explorer holds a subset of the graph.

**In the browser:** https://wanxinwanxin.github.io/lockstep/ (or `python3 -m http.server -d web 8000`). Relate's
WebAssembly build (`@relate/relate-wasm` 1.5.0, vendored in `web/vendor/relate-wasm/`, so the page never fetches a newer
one) loads the graph (`web/graph.json`, from `lockstep export-web`) and everything after that is Cypher in
the tab: the plan chart, each step's reasons and `BECAUSE` edges, the graph behind each step drawn as SVG, "why can't
this stack move to…", a Cypher console, and **Plan in this tab** for your own versions (`web/planner.js`, a port of the
Python planner; a parity test keeps them identical).

**For coding agents:** `.mcp.json` registers two MCP servers. Lockstep's ten tools (scan, stacks, status, why, plan,
steps, mark done, verify, prove, Cypher) work after `pip install -e .`. Relate's own (`relate serve --mcp`, read-only) needs the separate `relate` CLI,
which `pip install` does not provide: `sh scripts/install_relate_cli.sh` (below); without it, that
server just fails to start and Lockstep's still works. The skill in
`.claude/skills/lockstep/` says when to use it and
how: plan, one step at a time, lockstep steps in one deploy, flagged steps tested. Setup for other projects and a real
Claude Code run: [Lockstep for coding agents](docs/agents.md). Queries to try: [Cypher worth trying](docs/cypher.md).

**Tests:** `.venv/bin/pip install pytest && .venv/bin/pytest -q` (139 tests, offline, about 6 minutes on a quiet machine and 16 on a busy one; they include a check that every
intermediate stack of each example plan is declared compatible, the pin checks with a stand-in resolver, and
browser/Python planner parity if Node.js is installed). CI runs them on every push ([Tests](.github/workflows/tests.yml)).
**Rebuild from the public sources:** `.venv/bin/lockstep fetch && .venv/bin/lockstep build --plans --until 2027-12-01`
(the build alone works offline and reproduces the committed store file for file).

## Where the data lives

- **`data/store/`**: the persistent Relate store, a markdown-vault directory. `Release/`, `Product/`, `Stack/`, `Plan/` and
  `Step/` hold one file per node. `.relate/` holds Relate's manifest, schema and write-ahead log. Open it in Python with
  `relate.connect("data/store", read_only=True)` (installed above; a writable open rewrites the store's manifest and
  log), or with the `relate` CLI: install v1.5.0 with
  `sh scripts/install_relate_cli.sh` (the release binary for your machine, checked against the release's sha256s in
  `scripts/relate-v1.5.0.SHA256SUMS`; Relate's own `install.sh` always takes the newest release), then
  `relate -d data/store --read-only "MATCH (r:Release) RETURN count(r)"`. `.mcp.json` runs the same CLI as an MCP server.
- `data/raw/`: the cited extracts of every public API response the graph is built from, with retrieval timestamps.
- `data/curated/`: cited facts the registries get wrong (node-sass's real Node.js matrix, webpack 4's Node.js 16 ceiling before
  4.47.0 and react-scripts 3–4's, NumPy 2's ABI break, psycopg2 2.9 with Django 3.0, MarkupSafe 2.1 and Python 3.10 with old
  Jinja2, Jinja2 3.1 and itsdangerous 2.1 with Flask 1.x, SQLAlchemy 1.4 with Flask-SQLAlchemy before 2.5, Werkzeug
  2.1 with Flask-Login, Flask-WTF, Flask-JWT-Extended and Flask-HTTPAuth releases that import `safe_str_cmp`, Flask 3.0
  with Flask-SQLAlchemy before 3.0 and Flask-WTF 1.1.1, Flask-Migrate 3.0 with Flask-Script, each checked in the
  wheels), and `breaking.yml`: 26 releases that change an API, each with its migration notes.
- `data/catalog.yml`: which products the graph covers.
- **Outside the clone**, `check`, `plan` and `verify` keep caches you can delete at any time:
  `~/.cache/lockstep/` (PyPI metadata, resolver results, and one uv cache per Python version for `verify`, with the
  wheels and builds each step installed: five `check` runs on 2017–2023 repos took it from 34 MB to 244 MB; a week
  of sweeps, a few hundred runs, left 23 GB on our test machine) and the Python
  builds uv downloads (`~/.local/share/uv/python`, about 80–100 MB each). `plan` downloads them too, without asking,
  for its per-step pin checks: a 2020 repo that moves Python 3.7 → 3.12 fetches three, about 240 MB. `rm -rf ~/.cache/lockstep` removes the first; `uv python uninstall --all` the second, if nothing else of yours
  uses uv's Pythons.
- `examples/`: the six example stacks; the browser explorer shows the four whose packages are all in its core graph
  (the two Flask apps' pins bring in packages it leaves out to load fast), and the CLI and MCP have all six.
  `priya-shop` (a 2020 VM) and `dashboard-2022` (a 2022 VM, with the lockstep step) are illustrative. The other four were scanned from real public repos: `testdrivenio/django-on-docker@19554beaf1`
  (2020), `wagtail/bakerydemo@7803f451d2` (2021), and two Flask apps, `MLH/mlh-hackathon-flask-starter@94ce6a8fb7` and
  `greyli/albumy@dfb591fd50` (2021).

---

## For judges

| Criterion | Where to look |
|---|---|
| Relate and connected context | The product is the graph: compatibility, shipping and succession edges with evidence ([How it uses Relate](#how-it-uses-relate)). `why` is a multi-hop Cypher path (target → `REQUIRES` → product ← stack's release ← `SHIPS` from the OS). Bridge releases are a two-hop pattern; `traps` is one query over the whole graph. Plans live in the graph as `Step` nodes with `BECAUSE` edges, and `lockstep prove` checks every saved step with one Cypher query per step (CI runs it on all six plans). Relate runs as Python embedded, the CLI, MCP (`relate serve --mcp`) and WebAssembly. |
| Functionality and completeness | Scan → status → why → plan → save → step-by-step `done`, from the CLI, MCP, a Claude Code skill and the browser; `lockstep check owner/repo` for your own repo. **CI deploys every planned stack of four real repos and runs it: 71 of 71** (what the 71 are: [Evidence](#evidence)). Every step is also checked against the project's own pins with `uv pip compile`, and `verify` installs and imports each one. 139 tests. Thirty cold repos: [crash sweep](docs/try-other-repos.md#crash-sweep); twenty more, claims against app starts: [claim sweep](docs/try-other-repos.md#claim-sweep). |
| Usefulness | Every app ages onto end-of-life releases; the hard part is the order and the bridge releases (DRF 3.15.1, not 3.15.2). Every step says what it rests on: breaking releases (NumPy 2, pydantic 2, Python 3.12, …) with migration notes, versions outside the graph flagged, never dropped. Measured with Claude Code: without Lockstep, 4 of 69 stacks don't resolve and 29 feature releases are skipped; with it, 0 of 104 and 0 ([agent eval](experiments/agent-eval/RESULTS.md)). |
| Documentation and reproducibility | Use case first, then how it uses Relate, setup, and where the data lives. Clone, `pip install -e .`, and run: no keys, the store is in the repo, planning works offline. `lockstep fetch && lockstep build` rebuilds everything from public sources. |
| Creativity | Upgrades as a walk through compatible stack states; bridge releases and *lockstep* steps found by the search; OS-provided runtimes that move only with their OS; `UNDECLARED` support flagged as TEST. |

## Documentation

- [How Lockstep plans](docs/planner.md): step flags, the example plan in full, the search, evidence levels
- [Proof by installing](proof/RESULTS.md) and the [agent eval](experiments/agent-eval/RESULTS.md) (protocol, results,
  transcripts)
- [Coverage](docs/coverage.md): how much of what real repos pin Lockstep can check, and how the catalog was widened
- [History](docs/history.md): earlier runs of the proof and the agent eval, and what each one changed
- [Try it on other repos](docs/try-other-repos.md), [Lockstep for coding agents](docs/agents.md),
  [Cypher worth trying](docs/cypher.md)

## Credits

Built by Xin Wan, with Claude (Anthropic) as AI teammate, for the Relate by Neo4j Hackathon (December 2026).
Claude Code (Claude Opus) wrote most of the code with Xin, and a Claude Code run (Sonnet) served as the test agent.
Data: [endoflife.date](https://endoflife.date), [PyPI](https://pypi.org), [npm](https://www.npmjs.com),
[Launchpad](https://launchpad.net), [sources.debian.org](https://sources.debian.org), [Django documentation](https://docs.djangoproject.com).
Graph engine: [Relate](https://relatedb.ai) by Neo4j. License: MIT.
