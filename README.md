# Lockstep

**The upgrade order your stack can actually take, and the Relate graph path that explains every step.**

Relate's launch demo has a coding agent find what is stale in your dependencies. Lockstep answers the next question:
**in what order can you upgrade, so that every deploy in between still works?** Dependabot and the pip/npm resolvers
pick an end state; Lockstep plans the path, and the graph explains each step.

| [![Demo video, 1 min 56 s, narrated: click to watch](docs/img/video-thumb.png)](video/demo.mp4) | [![The explorer: click a step, see the graph behind it](docs/img/explorer.gif)](https://wanxinwanxin.github.io/lockstep/?step=5) |
|---|---|

> **Judge in 60 seconds**
> 1. **Nothing to install:** open the live explorer, **https://wanxinwanxin.github.io/lockstep/**. Relate runs in your
>    tab (WebAssembly). Click step **5**, see the graph behind it, then **Ask the graph**.
> 2. **Clone and run:** `git clone https://github.com/wanxinwanxin/lockstep && cd lockstep && python3 -m venv .venv && .venv/bin/pip install -e .`
>    then `.venv/bin/lockstep plan priya-shop --until 2027-12-01 -v`. No keys, no network.
> 3. **The checklist:** [For judges](#for-judges), mapping each judging criterion to evidence.

**Proof by installing.** CI deploys every intermediate stack of the plan for a real 2020 repo,
[testdrivenio/django-on-docker](https://github.com/testdrivenio/django-on-docker/tree/19554beaf1), each in its own
job on its own Python and PostgreSQL. It installs the pins, runs Django's checks and migrations, and serves two pages:
**13 of 13 stacks deploy and run** ([results](proof/RESULTS.md),
[run](https://github.com/wanxinwanxin/lockstep/actions/runs/46764935384)). The naive upgrade, the end state in one
deploy, doesn't even install. The first run found the one step the graph got wrong: psycopg2 2.9 breaks Django 3.0,
which neither package declares ([Django #32856](https://code.djangoproject.com/ticket/32856)). That is now a curated
fact, and the plan moves Django first.

**Agent eval.** Claude Code (Sonnet) planned the upgrade of 6 old projects (5 of them real 2020–21 repos), with and
without the Lockstep MCP server and skill. A script with no LLM checked every intermediate stack
([protocol](experiments/agent-eval/PROTOCOL.md), committed before the first run;
[results and transcripts](experiments/agent-eval/RESULTS.md)). Only the first row is independent of Lockstep; the
others use the graph Lockstep plans with, so they favour it:

| | Claude Code + web | + Lockstep |
|---|---|---|
| Stacks `uv pip compile` can't resolve (independent of Lockstep's graph) | 1 of 69 | **0 of 102** |
| Django and Wagtail feature releases skipped against their docs | 29 | **0** |
| Safe plans (goal met, every stack declared compatible), graded by the graph at run time, as pre-registered | 3 of 6 | **5 of 6** |
| The same, regraded with the two facts the graph learned since (one from the CI proof above) | 3 of 6 | 3 of 6 (Lockstep alone today: 5 of 6) |
| Cost and time, 6 runs | $1.16, 8.9 min | **$0.65, 2.5 min** |

[![The DRF 3.15.1 bridge as Lockstep draws it: the step moves DRF to 3.15.1, which runs with Python 3.8 and Django 3.2; DRF 3.12 and DRF 3.15.2 are ruled out](docs/img/bridge-graph.png)](https://wanxinwanxin.github.io/lockstep/?step=5)

*Step 5 of the example plan, drawn from the graph. DRF 3.15.1 is the bridge: it runs with Django 3.2 and with the next
Django releases. DRF 3.15.2 is ruled out (it dropped Django 3.2), and so is staying on DRF 3.12 (it doesn't support
Django 4.0).*

A plan calls a step **declared compatible** when every pair it touches is vouched for by the packages' own metadata
or a cited curated fact. It never calls a step safe when it isn't:
- **LOCKSTEP:** when no order of single upgrades works, the step moves several things in one deploy, and says why.
- **BREAKING:** the step crosses a release that changes an API (NumPy 2, pydantic 2, SQLAlchemy 2, Python 3.12, … with
  migration notes), so your code may have to change.
- **TEST:** the step relies on support the package allows but never declared.
- **UNVERIFIED:** the step moves a version older than the graph covers into it; every later step is checked.

```
$ lockstep plan dashboard-2022 --until 2027-12-01                (an illustrative Ubuntu 22.04 VM; trimmed)
 10. Upgrade the OS: Ubuntu 22.04 → 24.04, Node.js 12 → 18, PostgreSQL 14 → 16, Python 3.10 → 3.12
     — in lockstep with Create React App (react-scripts) 4 → 5  LOCKSTEP  BREAKING: test it
     why: Lockstep: react-scripts 4.0.3 does not support Node.js 18 (declares Node.js 10–16; issue-tracker);
          react-scripts 5.0.1 does not support Node.js 12 (declares >=14.0.0; engines) — so both change in one deploy.
     why: Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. …
```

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

## Use case

An app that went live in 2020 and was never upgraded now runs on releases that are past end of life:
Ubuntu 20.04, Python 3.8, Django 3.2, PostgreSQL 12, Node.js 14. Its maintainer (or the coding agent
they hand the job to) wants to get back to supported versions. The hard part is not knowing *what* the
new versions are. The hard part is the **order**, and which releases to pass through:

- Django 5.2 needs Python 3.10+ and PostgreSQL 14+.
- This server takes Python and PostgreSQL from Ubuntu, and Ubuntu 20.04 ships 3.8 and 12. So the OS has to move, and
  Ubuntu upgrades go one LTS at a time.
- Pillow 8.4, Gunicorn 20.0, Celery 5.0 and psycopg2-binary 2.8 don't declare the new Pythons, so they move first. Each
  one moves to the newest release that still runs on Python 3.8 *and* on what comes next.
- Django's own docs recommend going through each feature release, so 3.2 → 4.0 → 4.1 → 4.2 → 5.0 → 5.1 → 5.2.
- Django REST framework is the subtle one. DRF 3.15.**2** requires Django 4.2+. DRF 3.15.**1** still runs on Django 3.2
  *and* 4.2, so it is the bridge. Upgrade DRF to "latest" first and the deploy breaks; upgrade Django first and DRF 3.12
  breaks. Lockstep picks 3.15.1, and says why not 3.15.2.
- webpack 4 breaks on Node.js 17 and later (its `engines` field doesn't say so; the webpack issue tracker does), and
  node-sass is deprecated. Both have to go before Node.js moves.

A coding agent asked to "upgrade to supported versions" usually discovers these one failed `pip install` at a time.
Lockstep answers up front. It finds the plan with the fewest deploys in which **every intermediate stack is compatible**,
and it explains each step with the graph edges that force it, including why a library stops short of its newest
release. When no safe order of single upgrades exists, two components must change **in lockstep**, in one deploy (in
this graph: node-sass across Node.js 17 → 18). The planner finds those too.

The relationships *are* the product. "Requires", "compatible with", "ships", "next release" and "replaced by" are edges
between release nodes, from public sources, each edge carrying its evidence and source URL. A "why is this blocked?"
answer is a path through them. A plan is a walk through stack states that never leaves the compatible part of the
graph.

## How it uses Relate

- **Mode:** directory, using Relate's **markdown-vault** snapshot codec (`data/store/`). Every node is a markdown file
  and every relationship is a wikilink in its frontmatter.
- **Why this mode:**
  - The graph *is* a dataset of claims ("Django 5.2 supports PostgreSQL 14+, says the Django documentation"). In a
    markdown vault each claim is a readable line in a file, with its source URL next to it.
  - You can inspect the store on GitHub without installing anything, e.g. [`data/store/Release/django-3.2.md`](data/store/Release/django-3.2.md).
  - You can review it in a pull request. Correcting a compatibility fact is a one-line PR.
  - A saved plan is also browsable: each step is a node whose `BECAUSE` links point at the releases that force it, e.g.
    the DRF bridge step [`data/store/Step/priya-shop-plan-5.md`](data/store/Step/priya-shop-plan-5.md).
  - A directory, unlike `:memory:`, persists. Plans and progress (`lockstep done`) survive between agent sessions.
- **What the graph models:**

  | Node | What it is |
  |---|---|
  | `Product` | Ubuntu, Debian, Python, Node.js, PostgreSQL, MySQL, MariaDB, Django and 38 PyPI/npm packages (Flask, FastAPI, pydantic, SQLAlchemy, NumPy, pandas, scikit-learn, Celery, DRF, Wagtail, mysqlclient, webpack, Vite, Next.js, Jest, …) |
  | `Release` | one release line (Django 4.2, Python 3.12, Ubuntu 24.04, webpack 5 …), with release date, end-of-life date, latest patch |
  | `Stack` | an application: the releases it `USES`, and whether each comes from the OS packages or is installed by the app |
  | `Plan`, `Step` | a saved upgrade plan; each step `MOVES` releases forward, `BECAUSE` of other releases, `THEN` the next step |

  | Relationship | Meaning | Source |
  |---|---|---|
  | `(Release)-[:REQUIRES {spec, evidence, source}]->(Product)` | a release declares a constraint on a product | PyPI wheels, classifiers, `requires_python`, `requires_dist`; npm `engines`; Django docs |
  | `(Release)-[:COMPATIBLE_WITH {evidence, source}]->(Release)` | the constraint holds for that concrete release | derived from the line above |
  | `(OS Release)-[:SHIPS {package}]->(Release)` | Ubuntu 22.04 ships Python 3.10, PostgreSQL 14, MySQL 8.0 and MariaDB 10.6 | Launchpad, sources.debian.org |
  | `(Release)-[:NEXT]->(Release)` | the next release line of the same product | endoflife.date, registries |
  | `(Product)-[:REPLACED_BY]->(Product)` | node-sass is deprecated in favour of sass | npm, project README |
  | `(Release)-[:UNDECLARED {declared, source}]->(Release)` | allowed by the release's requirements, but newer than anything its classifiers declare | PyPI metadata |
  | `(Stack)-[:USES {provided_by}]->(Release)` | what an app runs on | `lockstep scan` |

## Setup and run

Prerequisites: Python 3.10+ and git. No API keys, no LLM, no server, and no network after the clone: the graph is in the repo.

```bash
git clone https://github.com/wanxinwanxin/lockstep && cd lockstep
python3 -m venv .venv && .venv/bin/pip install -e .     # installs relate-db (Relate's Python package)

.venv/bin/lockstep stacks                                # four example stacks are in the store
.venv/bin/lockstep status priya-shop                     # what is past end of life
.venv/bin/lockstep why priya-shop django=5.2             # what blocks Django 5.2, and what would unblock it
.venv/bin/lockstep plan priya-shop --until 2027-12-01 -v # the order, with reasons and what the packages declare
```

First result: a 17-step plan, each step explained (see [the example below](#the-plan-for-priya-shop)).
`--jump` gives a shorter plan that skips the Django feature releases the Django docs recommend going through.

Try it on your own project (a directory, or any public GitHub repo at a ref):

```bash
cp -r data/store /tmp/lockstep-store && export LOCKSTEP_STORE=/tmp/lockstep-store   # writes go to a scratch copy
.venv/bin/lockstep scan testdrivenio/django-on-docker@19554beaf1 --name dod --save   # a real Django repo, June 2020
.venv/bin/lockstep plan dod --until 2027-12-01 --save
.venv/bin/lockstep steps dod
.venv/bin/lockstep done dod 1        # after step 1 is deployed and tested
```

`scan --save`, `plan --save` and `done` write to the store (that is the point: plans and progress persist), so the
first line points them at a scratch copy and the committed `data/store` stays as it is. `--store PATH` works too,
before or after the command. The read-only commands above don't change any file.
Scanning a GitHub repo needs the network (the GitHub API, 60 requests an hour without a token; set `GITHUB_TOKEN` for
more); everything else runs offline.

### Try it on other repos

Six real repos from 2020–21 that were not used to build Lockstep, scanned the way you would scan yours. Each row is
the real result of `lockstep scan <repo> --save` and `lockstep plan <name> --until 2027-12-01`, on a copy of the store.

| Repo, as of | What the scan reads | The plan |
|---|---|---|
| **Flask:** `CTFd/CTFd@2.5.0` (June 2020) | Python 3.7 (an Alpine image, so the OS is not checked), Flask 1.1, SQLAlchemy 1.3, Gunicorn 19.10, redis-py 3.3, MariaDB 10.4, webpack 4, node-sass 4. `requests>=2.20.0` is flagged as a range | 11 deploys, under 1 s. Python stops at 3.8 on the way to 3.12, because no redis-py release declares both 3.7 and 3.12: redis-py moves 5.0 → 6.1 in between. node-sass is replaced by Dart Sass |
| **FastAPI:** `Netflix/dispatch@v20200702` (July 2020) | Python 3.8 on Debian 10 (`python:3.8-buster`), Node.js 12 (`.nvmrc`), TypeScript 3 and ESLint 6 from the Vue frontend. FastAPI, SQLAlchemy, Uvicorn and four more are unpinned, so they are listed and left out | 5 deploys, 1 s: Debian 10 → 11 → 12 (one release at a time), Node.js 12 → 24, ESLint 6 → 10, Python 3.8 → 3.12 |
| **Django + Celery:** `PostHog/posthog@1.10.0` (July 2020) | 15 components: Python 3.8 (from `production.Dockerfile`), Django 3.0, Celery 4.4, DRF 3.11, NumPy 1.18, pandas 1.0, psycopg2-binary 2.8, webpack 4, … | 33 deploys, 15 s. Django one feature release at a time, DRF through the 3.15.1 bridge, and pandas reaches 2.3 before NumPy 2.0 (pandas before 2.2.2 breaks on NumPy 2's ABI). Too big for the shortest-plan search, so a faster search found it, and the plan says so |
| **Express:** `sahat/hackathon-starter@6.0.0` (January 2020) | Node.js 12 (`node:12-slim`), Express 4, node-sass 4, ESLint 6. The `mongo:3.6` image is outside the catalog, and the scan says so | 3 deploys: replace node-sass with Dart Sass first (node-sass 4 runs on Node.js 14 at most), then Node.js 12 → 24, then ESLint 6 → 10. Express 4 stays |
| **Ranges:** `wger-project/wger@2.0` (May 2021) | `Django~=3.1.8` pins the 3.1 line. `pillow~=8.2`, `djangorestframework~=3.12` and `django-cors-headers>=3.0` are ranges: each is flagged, and the oldest version it allows is assumed. Python 3.8 and Node.js 10 come from Ubuntu 20.04's apt (`python3-pip`, `nodejs`) | 24 deploys, 15 s. Each Ubuntu upgrade (20.04 → 22.04 → 24.04) carries Python and Node.js with it. One TEST step: django-storages 1.14 doesn't declare Django 5.2, as in bakerydemo. Found by the faster search |
| **Poetry:** `nsidnev/fastapi-realworld-example-app@9f1be60d9e` (February 2021) | `pyproject.toml` caret ranges, settled by `poetry.lock` (`pydantic = "^1.6"` is locked at 1.7.3); Python 3.8, PostgreSQL 11 | 6 deploys, under 1 s: FastAPI 0.61 → 0.124, Uvicorn 0.13 → 0.33, pydantic 1.7 → 2.10, psycopg2-binary 2.8.6 → 2.9.10, then Python 3.8 → 3.12 and PostgreSQL 11 → 16 |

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

### In the browser

Open https://wanxinwanxin.github.io/lockstep/ (or serve `web/` locally: `python3 -m http.server -d web 8000`).
The page loads Relate's WebAssembly build, loads the graph into it (`web/graph.json`, exported from `data/store` with
`lockstep export-web`), and then works only with Cypher in the tab:

- the plan chart of each saved plan (one column per deploy), and for each step its reasons, `BECAUSE` edges and a live
  query checking that every pair in the stack after the step is declared compatible
- **the graph behind each step, drawn**: what the step moves in, the `COMPATIBLE_WITH`/`REQUIRES`/`UNDECLARED`/`SHIPS`
  edges it runs with, and the releases ruled out, all from Cypher in the tab; and each "why" answer drawn the same way
  (plain SVG; NVL's licence only allows it with Neo4j's own products)
- **✎ Edit stack** and **Plan in this tab**: pick your own versions and goal date, and `web/planner.js` plans the stack
  in the browser. It is a port of the Python planner over the same Cypher. `web/test/parity.mjs` (run by `pytest`)
  checks that both give identical plans.
- "Why can't this stack just move to…", and a Cypher console with sample queries

### For coding agents (MCP and a skill)

`.mcp.json` registers two MCP servers for Claude Code (or any MCP host) opened in this folder:

- `lockstep`: the domain tools `lockstep_scan`, `lockstep_status`, `lockstep_why`, `lockstep_plan`, `lockstep_steps`,
  `lockstep_mark_done` and `lockstep_cypher`.
- `relate`: Relate's own MCP server (`relate serve --mcp stdio --database data/store --read-only`) for raw Cypher.
  It needs the `relate` CLI.

The skill in [`.claude/skills/lockstep/SKILL.md`](.claude/skills/lockstep/SKILL.md) tells the agent when to reach for
Lockstep: before any runtime, framework, database or OS upgrade. It also says how to work: scan, plan, then one step at
a time, keeping lockstep steps in one deploy, and marking each step done in the graph after its tests pass.

To use both in any other project:

```bash
claude mcp add lockstep -- "$PWD/.venv/bin/lockstep" mcp     # run from the lockstep checkout
mkdir -p ~/.claude/skills && cp -r .claude/skills/lockstep ~/.claude/skills/
```

A real run: we gave Claude Code (Sonnet) the skill and the MCP server, in a copy of
[`tests/fixtures/old-app`](tests/fixtures/old-app), and asked: *"This shop app has not been upgraded since 2020. Get it
off end-of-life versions, with a goal date of 2027-12-01. Plan first and show me the plan. Then do step 1 only: edit the
files, and mark the step done."* In the session the video replays, it loaded the skill, called `lockstep_scan` and
`lockstep_plan` (save), edited `requirements.txt` for step 1 only (`Pillow>=8.4.0` → `Pillow==10.4.0`), and called
`lockstep_mark_done`. An earlier run flagged that the scanner had treated `psycopg2` as `psycopg2-binary`. That was a
real modeling shortcut, and it is now fixed: `psycopg2` is its own product.

### Cypher worth trying

```bash
.venv/bin/lockstep traps     # adjacent releases anywhere in the graph that force a library to move in the same deploy
```

`traps` runs one Cypher query over the whole graph. For adjacent releases `a → b` of any product, it finds libraries
that have releases supporting `a` and releases supporting `b`, but no single release supporting both, so crossing from
`a` to `b` forces that library to change in the same deploy. (An OS upgrade can jump a runtime over several releases at
once, like Node.js 12 → 18 on Ubuntu 24.04; the planner catches those per stack, as in `dashboard-2022`.)

```cypher
MATCH (a:Release)-[:NEXT]->(b:Release)
MATCH (p:Product {name: a.product})
MATCH (lib:Product)<-[:RELEASE_OF]-(:Release)-[:REQUIRES]->(p)
WITH DISTINCT a, b, lib
WHERE EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(a) }
  AND EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(b) }
  AND NOT EXISTS { MATCH (a)<-[:COMPATIBLE_WITH]-(r:Release)-[:COMPATIBLE_WITH]->(b) WHERE r.product = lib.name }
RETURN a.product AS product, a.cycle AS from, b.cycle AS to, lib.name AS library
```

With release lines split at patch level (below), it finds one: Node.js 17 → 18 with node-sass. The opposite question,
which release *bridges* two releases, is a two-hop pattern:

```cypher
MATCH (:Release {name: 'django-3.2'})<-[:COMPATIBLE_WITH]-(r:Release {product: 'djangorestframework'})
      -[:COMPATIBLE_WITH]->(:Release {name: 'django-4.2'})
RETURN r.name, r.latest          // djangorestframework-3.15.1, the only bridge
```

The explorer's Cypher console has these and five more as one-click samples.

### Rebuild the graph from the public sources

```bash
.venv/bin/lockstep fetch     # endoflife.date, PyPI, npm, Launchpad, sources.debian.org, Django docs → data/raw/
.venv/bin/lockstep build --plans --until 2027-12-01   # data/raw/ → data/store/ (works offline from the committed data/raw/)
# From the committed data/raw/, the rebuilt store matches the committed one file for file (only the mtimes in
# Relate's manifest differ).
```

Add a product by adding a few lines to [`data/catalog.yml`](data/catalog.yml).

### Tests

```bash
.venv/bin/pip install pytest && .venv/bin/pytest -q
```

The tests cover graph facts, the `why` query, the scanner, saving a plan and marking steps done, and an MCP round trip.
For all four example stacks they also re-check every intermediate stack of the plan with an independent Cypher query
against the store; any pair resting on an `UNDECLARED` edge must be flagged by the step that introduces it. A
regression test pins the DRF 3.15.1 bridge. Others pin the curated facts (NumPy 2, psycopg2 2.9 with Django 3.0),
breaking releases, versions older than the graph, the dashboard's lockstep, the faster-search fallback, and the shapes
real repos threw at the scanner (hashes, ranges, lock files, apt-installed Python, named Dockerfiles). If Node.js is
installed, they run the browser planner parity check too, on the four examples and on the PostHog and wger stacks
(26 tests in all). The [plan proof](proof/RESULTS.md) runs in CI. Tests work on a scratch copy of the store, so your own scans and `done` marks don't affect them.

## Where the data lives

- **`data/store/`**: the persistent Relate store, a markdown-vault directory. `Release/`, `Product/`, `Stack/`, `Plan/` and
  `Step/` hold one file per node. `.relate/` holds Relate's manifest, schema and write-ahead log. Open it with
  `relate -d data/store`, or with `relate.connect("data/store")` in Python.
- `data/raw/`: the cited extracts of every public API response the graph is built from, with retrieval timestamps.
- `data/curated/`: facts that registries get wrong, each with its source: node-sass's real Node.js support matrix (its
  README), webpack 4's Node.js 16 ceiling (webpack#14532) and react-scripts 3–4's, inherited from it (CRA#11562), NumPy
  2's ABI break for pandas before 2.2.2, Matplotlib before 3.8.4 and scikit-learn before 1.4.2 (numpy#26191),
  psycopg2 2.9's break with Django 2.2 and 3.0 (Django #32856, found by the CI proof), and `breaking.yml`: 14 releases
  that change an API, each with its migration notes.
- `data/catalog.yml`: which products the graph covers.
- `examples/`: the four example stacks. `priya-shop` (a 2020 VM) and `dashboard-2022` (a 2022 VM, with the lockstep
  step) are illustrative. The other two were scanned from real public repos as they were in 2020 and 2021:
  `testdrivenio/django-on-docker@19554beaf1` and `wagtail/bakerydemo@7803f451d2`.

---

## For judges

| Criterion | Where to look |
|---|---|
| Relate and connected context | The product is the graph: compatibility, shipping and succession edges with evidence ([How it uses Relate](#how-it-uses-relate)). `why` is a multi-hop Cypher path (target → `REQUIRES` → product ← stack's release ← `SHIPS` from the OS). Bridge releases are a two-hop pattern; `traps` is one query over the whole graph. Plans live in the graph as `Step` nodes with `BECAUSE` edges. Relate runs as Python embedded, the CLI, MCP (`relate serve --mcp`) and WebAssembly. |
| Functionality and completeness | Scan → status → why → plan → save → step-by-step `done`, from the CLI, MCP, a Claude Code skill and the browser. **CI deploys every planned stack of a real 2020 repo and runs it: 13 of 13** ([proof](proof/RESULTS.md)). The [agent eval](experiments/agent-eval/RESULTS.md) runs on five real 2020–21 repos; [six more](#try-it-on-other-repos) were scanned and planned cold. A real lockstep step in `dashboard-2022`. 26 tests. |
| Usefulness | Every app ages onto end-of-life releases; the hard part is the order and the bridge releases (DRF 3.15.1, not 3.15.2). A plan never calls a step safe when it isn't: breaking releases (NumPy 2, pydantic 2, Python 3.12, …) are flagged with migration notes, versions outside the graph are flagged, never dropped. Measured: without Lockstep, Claude Code's plans skipped 29 feature releases and 1 of 69 stacks fails `uv pip compile`; with it, 0 of 102 ([results](experiments/agent-eval/RESULTS.md), graded honestly against today's graph too). |
| Documentation and reproducibility | Clone, `pip install -e .`, and run: no keys, no network, the store is in the repo. `lockstep fetch && lockstep build` rebuilds everything from public sources. |
| Creativity | Upgrades as a walk through compatible stack states; bridge releases and *lockstep* steps found by the search; OS-provided runtimes that move only with their OS; `UNDECLARED` support flagged as TEST. |

## The plan for priya-shop

`lockstep plan priya-shop --until 2027-12-01` (goal: nothing past end of life before 2027-12-01, no deprecated packages):

| # | Step | Why now (first reason; `lockstep plan -v` shows them all) |
|---|---|---|
| 1 | Pillow 8.4 → 10.4 | Must happen before step 14: Pillow 8.4.0 does not support Python 3.12. Why not Pillow 11.0.0: it does not support Python 3.8, which the stack runs at this step |
| 2 | Gunicorn 20.0.4 → 23.0 | Must happen before step 9: Gunicorn 20.0.4 does not support Python 3.10. Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step |
| 3 | Celery 5.0 → 5.5 | Must happen before step 9: Celery 5.0.5 does not support Python 3.10. Why not Celery 5.6.3: it does not support Python 3.8, which the stack runs at this step |
| 4 | psycopg2-binary 2.8.6 → 2.9.10 | Must happen before step 9: psycopg2-binary 2.8.6 does not support Python 3.10. Why not psycopg2-binary 2.9.12: it does not support Python 3.8, which the stack runs at this step |
| 5 | Django REST framework 3.12 → 3.15.1 | Must happen before step 6: Django REST framework 3.12.4 does not support Django 4.0. Why not Django REST framework 3.15.2: it does not support Django 3.2, which the stack runs at this step |
| 6 | Django 3.2 → 4.0 | Django 3.2 is past end of life (2024-04-01). Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone |
| 7 | Django 4.0 → 4.1 | Django 4.0 is past end of life (2023-04-01). Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone |
| 8 | Django 4.1 → 4.2 | Django 4.1 is past end of life (2023-12-01). Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone |
| 9 | **OS:** Ubuntu 20.04 → 22.04, PostgreSQL 12 → 14, Python 3.8 → 3.10 | Ubuntu 20.04 is past end of life (2025-05-31). Ubuntu upgrades go one LTS at a time, so Ubuntu 22.04 is a stepping stone |
| 10 | Django REST framework 3.15.1 → 3.17 | Must happen before step 12: Django REST framework 3.15.1 does not support Django 5.1. Why not Django REST framework 3.18.3: it does not support Django 4.2, which the stack runs at this step |
| 11 | Django 4.2 → 5.0 | Django 4.2 is past end of life (2026-04-07). Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone |
| 12 | Django 5.0 → 5.1 | Django 5.0 is past end of life (2025-04-02). Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone |
| 13 | Django 5.1 → 5.2 | Django 5.1 is past end of life (2025-12-03) |
| 14 | **OS:** Ubuntu 22.04 → 24.04, PostgreSQL 14 → 16, Python 3.10 → 3.12 | Ubuntu 22.04 reaches end of life on 2027-06-01, before your goal date 2027-12-01 |
| 15 | webpack 4 → 5 | Must happen before step 17: webpack 4.47.0 does not support Node.js 24 |
| 16 | Replace node-sass 4 → Dart Sass (sass) 1.99 | Node Sass is deprecated (npm deprecation notice and README). Dart Sass, the `sass` package, is the drop-in replacement |
| 17 | Node.js 14 → 24 | Node.js 14 is past end of life (2023-04-30) |

## How the planner works

1. One Cypher query per relationship type pulls the compatibility subgraph around the stack's products out of Relate.
2. A small constraint search picks the end state. The OS, runtimes, databases and frameworks take the smallest jump
   that is supported on the goal date, and every pair of releases in the end state must be compatible.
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
   2.0, Pillow 10, Celery 5, Flask 3, Channels 4, Wagtail 3, Python 3.12, Express 5, webpack 5, CRA 5, ESLint 9) is
   flagged BREAKING with the migration notes, and costs more, so the planner crosses one only when the goal needs it
   (a FastAPI app keeps pydantic 1.10 when it can).
8. A version older than the graph covers (FastAPI 0.54) is never dropped: the plan's first step moves it to the
   oldest release that fits the rest of the stack, flagged UNVERIFIED, and every later step is checked.
9. Products that share no edges (the Python server and the Node.js frontend build) are planned as separate tracks.
   When the exact search runs out of its budget (stacks with a dozen libraries that can move in any order), a weighted
   search (A* with the heuristic counted three, then eight times) finds a plan. Lockstep and TEST moves are weighted
   the same, so it still avoids them, and the plan says a shorter one may exist. `UNDECLARED` edges are used only
   between the products the end state needs them for.
10. Each step is explained by replaying the plan: if this release had stayed, which later step would have broken which
   edge? And for a library that stops short of its newest release: which edge rules out the next one?
11. `--save` writes the plan into the graph as `Step` nodes. `lockstep done` marks a step done (in order, unless
   `--force`) and moves the stack's `USES` edges.

**Release lines and their parts.** A `Release` node is a release line (Django 4.2, Pillow 12.3), described by its
latest patch. When a later patch *drops* support that an earlier patch declared, the line is split, and each part is
named after its last patch. DRF 3.15 becomes `3.15.1` (Django 3.0–5.0) and `3.15.2` (Django 4.2–5.0); psycopg2-binary
2.9 becomes five parts as its wheels drop old Pythons. A version pinned in a project resolves to the part that contains it.

Example of point 6, from the real `wagtail/bakerydemo` (2021): django-storages has no release that declares Django 5.2,
because its newest release, 1.14.6, declares Django up to 5.1. So that plan marks the Django 5.1 → 5.2 step *"TEST:
django-storages 1.14.6 does not declare Django 5.2 … but its requirements allow it"*. It is also 37 steps long, because
Wagtail goes one feature release at a time from 2.13 to 7.4 (and no Wagtail release is supported until the goal date,
which the plan says).

## Evidence levels

Every `COMPATIBLE_WITH` edge says how it is known:

| evidence | meaning |
|---|---|
| `wheel` | PyPI has a CPython wheel for that Python version (binary packages: no wheel, no install) |
| `classifier` | the package declares `Programming Language :: Python :: 3.x` / `Framework :: Django :: x.y` |
| `requires_python`, `requires_dist` | the release metadata's version specifiers |
| `engines` | npm `engines.node` |
| `django-docs` | the Django release's database notes ("Django supports PostgreSQL 14 and higher", "… MySQL 8.0.11 and higher") |
| `readme-matrix`, `issue-tracker` | curated, cited facts the registries get wrong |
| `breaking` (a property on the first release of a line) | the release changes an API; steps that cross it are flagged BREAKING with its migration notes |
| `UNDECLARED` (a separate edge type) | the package's requirements allow the release, but its classifiers stop earlier. Used only when nothing declared works, and always flagged |

Pairs that already run together in your stack count as compatible even if no edge vouches for them;
`lockstep status` lists them.

## Credits

Built by Xin Wan, with Claude (Anthropic) as AI teammate, for the Relate by Neo4j Hackathon (December 2026).
Claude Code (Claude Opus) wrote most of the code with Xin, and a Claude Code run (Sonnet) served as the test agent.
Data: [endoflife.date](https://endoflife.date), [PyPI](https://pypi.org), [npm](https://www.npmjs.com),
[Launchpad](https://launchpad.net), [sources.debian.org](https://sources.debian.org), [Django documentation](https://docs.djangoproject.com).
Graph engine: [Relate](https://relatedb.ai) by Neo4j. License: MIT.
