# Lockstep

**The upgrade order your stack can actually take, and the Relate graph path that explains every step.**

Dependabot and the pip/npm resolvers pick an end state. Lockstep plans the path, **the order of deploys in which every
stack in between still works**, and the Relate graph explains each step.

| [![Demo video, 1 min 50 s, narrated: click to watch](docs/img/video-thumb.png)](video/demo.mp4) | [![The explorer: click a step, see the graph behind it](docs/img/explorer.gif)](https://wanxinwanxin.github.io/lockstep/?step=2) |
|---|---|

> **Judge in 60 seconds**
> 1. **No install:** https://wanxinwanxin.github.io/lockstep/ runs Relate in your tab. Click step **2**, then
>    **Ask the graph**.
> 2. **Clone and plan** (no keys):
>    `git clone --depth 1 https://github.com/wanxinwanxin/lockstep && cd lockstep && python3 -m venv .venv && .venv/bin/pip install -e .`
>    then `.venv/bin/lockstep plan priya-shop --until 2027-12-01`: 14 deploys, each with a `do:` line.
> 3. **Your repo:** `.venv/bin/lockstep check owner/repo` scans, plans, and installs and imports each step, then prints
>    five lines (your clone's store is untouched). `testdrivenio/flask-on-docker@957eb97a1c` takes about 25 s: steps
>    1–3 fail the way the app already fails today (Flask 1.1.1 pinned, Jinja2 not), and steps 4–6 import. Add
>    `--set nodejs=14` when it can't find your Node.js. Plans for repos it hasn't seen are rougher:
>    [what to expect](#on-repos-it-hasnt-seen). The checklist: [For judges](#for-judges).

## Use case

An app that went live in 2020 and was never upgraded runs on releases past end of life: Ubuntu 20.04, Python 3.8,
Django 3.2, PostgreSQL 12, Node.js 14. Its maintainer, or the coding agent they hand the job to, knows the target
versions. The hard part is the **order**, and the releases to pass through:

- Django 5.2 needs Python 3.10+ and PostgreSQL 14+, which this server takes from Ubuntu: the OS has to move first, one
  LTS at a time, and the packages that don't declare the new Python have to move before it.
- Django's docs recommend each feature release in turn: 3.2 → 4.0 → 4.1 → 4.2 → 5.0 → 5.1 → 5.2.
- DRF 3.15.**2** requires Django 4.2+, but 3.15.**1** runs on Django 3.2 *and* 4.2, so it is the bridge. Upgrade DRF
  to "latest" first and the deploy breaks; upgrade Django first and DRF 3.12 breaks.
- webpack 4 breaks on Node.js 17+ (its `engines` field doesn't say so; the webpack issue tracker does).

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
packages' metadata or a cited curated fact) or flagged: **LOCKSTEP** (must change in one deploy), **BREAKING** (an
API-changing release, with its migration notes), **MAJOR** (a new major version with no
notes), **TEST** (support nobody declared), **UNVERIFIED** (older than the graph), **BLOCKED** (uv can't install it). Declared is the packages' word, not a proof: a requirement with no upper
bound counts only for the majors that existed when it was written, and known breaks are curated facts with sources.
Three checks go past the graph:

- **Your other pins.** A step raises a pin it needs raised (Django 4.2 needs `sqlparse>=0.3.1`); pins outside the graph
  are read from their own PyPI metadata; a lock file's indirect pins (Werkzeug under Flask) are planned too.
- **A resolver.** `uv pip compile` finds a version for every pin at every step, or the step is **BLOCKED**, naming the
  pin. That rules out conflicting pins only: nothing is installed.
- **An install-and-import check, `lockstep verify <stack>`** (minutes, so its own command): each step installed in a
  throwaway venv by uv and every pinned package imported. A failure between two releases in the graph becomes a
  `FAILS_WITH` fact with its traceback, and the plan is made again around it.

Each step gives one `do:` line with the exact requirement lines to change (`do: pin django==4.2.30 sqlparse>=0.3.1`).
Examples and definitions: [How Lockstep plans](docs/planner.md#step-flags).

### Evidence

**Proof by installing.** CI deploys every intermediate stack of Lockstep's plans for four real repos and runs it, each
in its own job on the official `python:<version>` image and a `postgres:<version>` service ([results](proof/RESULTS.md)):

- [testdrivenio/django-on-docker](https://github.com/testdrivenio/django-on-docker/tree/19554beaf1) (2020): **13 of 13
  stacks deploy and run** (the planned pins, Django's checks, migrations, two pages). The first run found a break the
  graph didn't know: psycopg2 2.9 breaks Django 3.0, which neither package declares
  ([Django #32856](https://code.djangoproject.com/ticket/32856)). It is now a curated fact.
- [wagtail/bakerydemo](https://github.com/wagtail/bakerydemo/tree/7803f451d2) (2021): **37 of 37 as fresh sites from
  each Wagtail's own template** (38 of 38 before adjacent library bumps were merged into one deploy); **its own 2021
  code breaks at 3 steps**. That code, unchanged, runs until the Django 4.0 step and then breaks
  where the plan now says BREAKING: Django 4.0 (`url()`), Wagtail 5.0 (`wagtail.core`), Wagtail 6.0 (ModelAdmin), three
  flags this proof added.
- [MLH/mlh-hackathon-flask-starter](https://github.com/MLH/mlh-hackathon-flask-starter/tree/94ce6a8fb7) (2019, a Flask
  app): **12 of 12 stacks install their whole pin set and serve the home page**, from Python 3.6 and Flask 1.0 to Python
  3.12 and Flask 2.2 (with Werkzeug, Jinja2, itsdangerous and MarkupSafe in one deploy). The app's own code, unchanged.
- [greyli/albumy](https://github.com/greyli/albumy/tree/dfb591fd50) (a 2021 Flask photo app): **6 of 6 stacks
  run `create_app()` and serve three pages**, planned through `lockstep verify`, so the pins carry what verify found by
  installing (flask-whooshee 0.9.1 for Flask-SQLAlchemy 3.1; flask-moment 1.0.6 and watchdog 7 without pathtools for
  Python 3.12). Its first CI run found the pathtools build that verify had missed (a cached wheel), now fixed.

The naive upgrade, the end state in one deploy, doesn't install for any of them.

**Agent eval.** Claude Code (Sonnet) planned the upgrade of 6 old projects (5 real 2020–21 repos) with and without
Lockstep's MCP server and skill; a script with no LLM checked every intermediate stack
([protocol](experiments/agent-eval/PROTOCOL.md), committed before the first run). The first row is independent of
Lockstep's graph; the others use it. The evening re-run, approved after Lockstep learned two breaks, ran under an
amendment committed beforehand ([results, transcripts](experiments/agent-eval/RESULTS.md)):

| | Claude Code + web | + Lockstep, morning | + Lockstep, evening re-run |
|---|---|---|---|
| Stacks `uv pip compile` can't resolve (independent of Lockstep's graph) | 4 of 69 | 0 of 102 | **0 of 104** |
| Django and Wagtail feature releases skipped against their docs | 29 | 0 | **0** |
| Safe plans, graded by the graph of their run (pre-registered) | 3 of 6 | 5 of 6 | **5 of 6** |
| Safe plans, graded by today's graph (stricter since Dec 2: bare `>=` bounds, wheel-checked breaks) | 1 of 6 | 2 of 6 (was 3) | **4 of 6** (was 5) |
| Cost and time, 6 runs | $1.16, 8.9 min | $0.65, 2.5 min | **$0.69, 2.2 min** |

No fully declared plan exists for the sixth project (bakerydemo); the best is one pair flagged TEST. The grader replays
only pins of packages in Lockstep's catalog, so widening it (below) let both checks see more of the plans without
Lockstep: uv went from 1 to 4 of 69 (MarkupSafe 2.0.1 with Werkzeug 2.2.3), today's graph from 3 to 1 of 6 safe. The
stricter graph of Dec 2 (a bare `>=` bound counts only for the majors that existed when it was written) flags both
Lockstep runs' plans for one project: they keep Channels 3.0 through Django 4.0–5.0, which its `Django>=2.2`, written
before Django 4, doesn't declare. Lockstep's own plan for it moves Channels instead and stays safe (5 of 6 overall).

**Coverage.** The graph plans **47% of the packages 12 real repos pin** (13% at first, 43% after the first widening,
47% with Django and Flask plugins), and 44% (14%, 41%) on 6 more repos that played no part in choosing the catalog
([coverage](docs/coverage.md)). Pins outside the graph are still checked at each step, by their own metadata and uv.

## How it uses Relate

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
  | `Product` | 298 products: Ubuntu, Debian, Python, Node.js, PostgreSQL, MySQL, MariaDB, Django, and 290 PyPI/npm packages picked by rule from what real apps pin, including the 100 most-downloaded Django and Flask plugins ([coverage](docs/coverage.md)). 4,294 releases, 64,988 `COMPATIBLE_WITH`, 29,340 `UNDECLARED` and 86 `FAILS_WITH` edges (68,713 and 22,069 before a requirement with no upper bound counted only for the majors that had shipped when it was written; `FAILS_WITH` pairs failed to import when installed together). Requirements come from PyPI's JSON API, or, for the 178 release lines where it shows none because an sdist was uploaded first (alembic 1.4–1.12), from the wheel's own METADATA. The browser explorer loads the 46 core products (795 releases) so it opens in about 4 s (median 3.9 s, 3.6 to 5.2 s, five cold loads from GitHub Pages on a quiet machine); the CLI and MCP use all of them |
  | `Release` | one release line (Django 4.2, Python 3.12, Ubuntu 24.04, webpack 5 …), with release date, end-of-life date, latest patch |
  | `Stack` | an application: the releases it `USES`, and whether each comes from the OS packages or is installed by the app |
  | `Plan`, `Step` | a saved upgrade plan; each step `MOVES` releases forward, `BECAUSE` of other releases, `THEN` the next step |

  | Relationship | Meaning | Source |
  |---|---|---|
  | `(Release)-[:REQUIRES {spec, evidence, source}]->(Product)` | a release declares a constraint on a product | PyPI wheels, classifiers, `requires_python`, `requires_dist`; npm `engines`; Django docs |
  | `(Release)-[:COMPATIBLE_WITH {evidence, source}]->(Release)` | the constraint holds for that concrete release | derived from the line above |
  | `(OS Release)-[:SHIPS {package}]->(Release)` | Ubuntu 22.04 ships Python 3.10, PostgreSQL 14, MySQL 8.0 and MariaDB 10.6 | Launchpad, sources.debian.org |
  | `(Release)-[:NEXT]->(Release)` | the next release line of the same product | endoflife.date, registries |
  | `(Product)-[:REPLACED_BY]->(Product)` | node-sass → sass, flask-restplus → flask-restx, django-rest-auth → dj-rest-auth, PyCrypto → PyCryptodome: each unmaintained, each with a cited successor | npm, project README, PyPI |
  | `(Release)-[:UNDECLARED {declared, source}]->(Release)` | allowed by the release's requirements, but newer than anything its classifiers declare | PyPI metadata |
  | `(Stack)-[:USES {provided_by}]->(Release)` | what an app runs on | `lockstep scan` |

## Setup and run

Prerequisites: Python 3.10+ and git. No API keys, no LLM, no server: the graph is in the repo, and planning works
offline. Online, `lockstep plan` also checks each step against your own pins (PyPI metadata and `uv pip compile`,
installed with the package); offline, or with `--no-check`, it says those checks didn't run.

```bash
git clone --depth 1 https://github.com/wanxinwanxin/lockstep && cd lockstep   # about 100 MB; the full history is over 200 MB
python3 -m venv .venv && .venv/bin/pip install -e .     # installs relate-db (Relate's Python package)

.venv/bin/lockstep stacks                                # six example stacks are in the store
.venv/bin/lockstep status priya-shop                     # what is past end of life
.venv/bin/lockstep why priya-shop django=5.2             # what blocks Django 5.2, and what would unblock it
.venv/bin/lockstep plan priya-shop --until 2027-12-01 -v # the order, with reasons and what the packages declare
```

First result: a 14-step plan, each step explained ([in full](docs/planner.md#the-plan-for-priya-shop)). These commands
don't change any file.

On your own project (a directory, or any public GitHub repo at a ref), in one command that leaves the store as it is:

```bash
.venv/bin/lockstep check owner/repo        # scan, plan, install and import each step; a five-line summary
```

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

Scanning GitHub uses its API (60 requests an hour without a token; set `GITHUB_TOKEN` for more).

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

### On repos it hasn't seen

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
  pre-commit, …) are set aside by name even when `requirements.txt` pins them; and no fix ever lowers a pin.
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
- **Results on nine repos scanned cold**, failures included: [Try it on other repos](docs/try-other-repos.md).

**In the browser:** https://wanxinwanxin.github.io/lockstep/ (or `python3 -m http.server -d web 8000`). Relate's
WebAssembly build loads the graph (`web/graph.json`, from `lockstep export-web`) and everything after that is Cypher in
the tab: the plan chart, each step's reasons and `BECAUSE` edges, the graph behind each step drawn as SVG, "why can't
this stack move to…", a Cypher console, and **Plan in this tab** for your own versions (`web/planner.js`, a port of the
Python planner; a parity test keeps them identical).

**For coding agents:** `.mcp.json` registers two MCP servers. Lockstep's (scan, status, why, plan, steps, mark done,
Cypher) works after `pip install -e .`. Relate's own (`relate serve --mcp`, read-only) needs the separate `relate` CLI,
which `pip install` does not provide: `curl -sSfL https://relatedb.ai/install.sh | bash` (below); without it, that
server just fails to start and Lockstep's still works. The skill in
`.claude/skills/lockstep/` says when to use it and
how: plan, one step at a time, lockstep steps in one deploy, flagged steps tested. Setup for other projects and a real
Claude Code run: [Lockstep for coding agents](docs/agents.md). Queries to try: [Cypher worth trying](docs/cypher.md).

**Tests:** `.venv/bin/pip install pytest && .venv/bin/pytest -q` (50 tests, offline, about 6 minutes on a quiet machine; they include a check that every
intermediate stack of each example plan is declared compatible, the pin checks with a stand-in resolver, and
browser/Python planner parity if Node.js is installed).
**Rebuild from the public sources:** `.venv/bin/lockstep fetch && .venv/bin/lockstep build --plans --until 2027-12-01`
(the build alone works offline and reproduces the committed store file for file).

## Where the data lives

- **`data/store/`**: the persistent Relate store, a markdown-vault directory. `Release/`, `Product/`, `Stack/`, `Plan/` and
  `Step/` hold one file per node. `.relate/` holds Relate's manifest, schema and write-ahead log. Open it in Python with
  `relate.connect("data/store")` (installed above), or with the `relate` CLI: install it with
  `curl -sSfL https://relatedb.ai/install.sh | bash` (or a binary from github.com/relatedb/relate/releases), then
  `relate -d data/store --read-only "MATCH (r:Release) RETURN count(r)"`. `.mcp.json` runs the same CLI as an MCP server.
- `data/raw/`: the cited extracts of every public API response the graph is built from, with retrieval timestamps.
- `data/curated/`: cited facts the registries get wrong (node-sass's real Node.js matrix, webpack 4's and react-scripts
  3–4's Node.js 16 ceiling, NumPy 2's ABI break, psycopg2 2.9 with Django 3.0, MarkupSafe 2.1 and Python 3.10 with old
  Jinja2, Jinja2 3.1 and itsdangerous 2.1 with Flask 1.x, each checked in the wheels), and `breaking.yml`: 24 releases that
  change an API, each with its migration notes.
- `data/catalog.yml`: which products the graph covers.
- `examples/`: the six example stacks. `priya-shop` (a 2020 VM) and `dashboard-2022` (a 2022 VM, with the lockstep
  step) are illustrative. The other four were scanned from real public repos: `testdrivenio/django-on-docker@19554beaf1`
  (2020), `wagtail/bakerydemo@7803f451d2` (2021), and two Flask apps, `MLH/mlh-hackathon-flask-starter@94ce6a8fb7` and
  `greyli/albumy@dfb591fd50` (2021).

---

## For judges

| Criterion | Where to look |
|---|---|
| Relate and connected context | The product is the graph: compatibility, shipping and succession edges with evidence ([How it uses Relate](#how-it-uses-relate)). `why` is a multi-hop Cypher path (target → `REQUIRES` → product ← stack's release ← `SHIPS` from the OS). Bridge releases are a two-hop pattern; `traps` is one query over the whole graph. Plans live in the graph as `Step` nodes with `BECAUSE` edges. Relate runs as Python embedded, the CLI, MCP (`relate serve --mcp`) and WebAssembly. |
| Functionality and completeness | Scan → status → why → plan → save → step-by-step `done`, from the CLI, MCP, a Claude Code skill and the browser. **CI deploys every planned stack of four real repos and runs it: 13 of 13, 37 of 37 bakerydemo stacks as fresh template sites, 12 of 12 and 6 of 6 for two Flask apps** (bakerydemo's own 2021 code breaks at 3 steps, now flagged BREAKING; 68 stacks, one CI job each; [proof](proof/RESULTS.md)). The [agent eval](experiments/agent-eval/RESULTS.md) runs on five real 2020–21 repos; [nine more](docs/try-other-repos.md) were scanned and planned cold, with `lockstep check` for your own. A real lockstep step in `dashboard-2022`. Every step is also checked against the project's own pin file: pins outside the graph by their own metadata, and the whole set with `uv pip compile` (a step it can't resolve is BLOCKED, naming the pin; a pin with no release for the step becomes one "replace or remove it first" deploy). 50 tests. |
| Usefulness | Every app ages onto end-of-life releases; the hard part is the order and the bridge releases (DRF 3.15.1, not 3.15.2). Every step says what it rests on: breaking releases (NumPy 2, pydantic 2, Python 3.12, …) are flagged with migration notes, versions outside the graph are flagged, never dropped. The graph plans 47% of what 12 real repos pin, 44% on 6 it wasn't tuned on, including the 100 most-downloaded Django and Flask plugins; the rest are checked step by step from their own metadata. Measured: without Lockstep, Claude Code's plans skipped 29 feature releases and 4 of 69 stacks fail `uv pip compile` (1 of 69 before the catalog widened let the grader see their MarkupSafe pin); with it, 0 of 102 ([results](experiments/agent-eval/RESULTS.md), graded against today's graph too). |
| Documentation and reproducibility | Use case first, then how it uses Relate, setup, and where the data lives. Clone, `pip install -e .`, and run: no keys, the store is in the repo, planning works offline. `lockstep fetch && lockstep build` rebuilds everything from public sources. |
| Creativity | Upgrades as a walk through compatible stack states; bridge releases and *lockstep* steps found by the search; OS-provided runtimes that move only with their OS; `UNDECLARED` support flagged as TEST. |

## Documentation

- [How Lockstep plans](docs/planner.md): step flags, the example plan in full, the search, evidence levels
- [Proof by installing](proof/RESULTS.md) and the [agent eval](experiments/agent-eval/RESULTS.md) (protocol, results,
  transcripts)
- [Coverage](docs/coverage.md): how much of what real repos pin Lockstep can check, and how the catalog was widened
- [Try it on other repos](docs/try-other-repos.md), [Lockstep for coding agents](docs/agents.md),
  [Cypher worth trying](docs/cypher.md)

## Credits

Built by Xin Wan, with Claude (Anthropic) as AI teammate, for the Relate by Neo4j Hackathon (December 2026).
Claude Code (Claude Opus) wrote most of the code with Xin, and a Claude Code run (Sonnet) served as the test agent.
Data: [endoflife.date](https://endoflife.date), [PyPI](https://pypi.org), [npm](https://www.npmjs.com),
[Launchpad](https://launchpad.net), [sources.debian.org](https://sources.debian.org), [Django documentation](https://docs.djangoproject.com).
Graph engine: [Relate](https://relatedb.ai) by Neo4j. License: MIT.
