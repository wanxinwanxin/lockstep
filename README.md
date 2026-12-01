# Lockstep

**The upgrade order your stack can actually take, and the Relate graph path that explains every step.**

**Live explorer, with Relate running in your browser tab (WebAssembly, nothing to install): https://wanxinwanxin.github.io/lockstep/**

[![The lockstep chart: one column per deploy, one row per component; step 7 moves Django and Django REST framework together](docs/img/chart.png)](https://wanxinwanxin.github.io/lockstep/?step=7)

```
$ lockstep why priya-shop django=5.2
django-5.2 on stack priya-shop: blocked
  ✗ needs PostgreSQL 14 and higher; you run PostgreSQL 12   [django-docs]
      your PostgreSQL comes from the OS: Ubuntu 22.04 is the first release that ships PostgreSQL 14
  ✗ needs Python 3.10–3.14; you run Python 3.8              [classifier]
      your Python comes from the OS: Ubuntu 22.04 is the first release that ships Python 3.10
  and moving to it would break:
  ✗ djangorestframework-3.12 declares Django 2.2–3.1        [classifier]
```

## Use case

An app that went live in 2020 and was never upgraded now runs on releases that are past end of life:
Ubuntu 20.04, Python 3.8, Django 3.2, PostgreSQL 12, Node.js 14. Its maintainer (or the coding agent
they hand the job to) wants to get back to supported versions. The hard part is not knowing *what* the
new versions are. The hard part is the **order**:

- Django 5.2 needs Python 3.10+ and PostgreSQL 14+.
- This server takes Python and PostgreSQL from Ubuntu, and Ubuntu 20.04 ships 3.8 and 12. So the OS has to move first.
- Ubuntu upgrades go one LTS at a time.
- Celery 5.0, Gunicorn 20.0 and DRF 3.12 do not declare Python 3.10, and psycopg2-binary 2.8 has no Python 3.10 wheel.
  So they have to move before the OS does.
- DRF 3.14 (the newest DRF that still runs on Python 3.8 next to Django 3.2) does not declare Django 4.2, and the DRF
  releases that do declare Django 4.2 do not declare Django 3.2. Neither can move first, so the two have to change
  **in lockstep**, in the same deploy.
- webpack 4 breaks on Node.js 17 and later (its `engines` field doesn't say so; the webpack issue tracker does).

A coding agent asked to "upgrade to supported versions" usually discovers these one failed `pip install` at a time.
Lockstep answers the question up front. It finds the plan with the fewest deploys in which **every intermediate stack is
compatible**, and it explains each step with the graph edges that force its position.

The relationships *are* the product. "Supports", "ships", "requires", "next release" and "replaced by" are edges between
release nodes, from public sources, each edge carrying its evidence and source URL. A "why is this blocked?" answer is a
path through them. A plan is a walk through stack states that never leaves the compatible part of the graph.

## How it uses Relate

- **Mode:** directory, using Relate's **markdown-vault** snapshot codec (`data/store/`). Every node is a markdown file
  and every relationship is a wikilink in its frontmatter.
- **Why this mode:**
  - The graph *is* a dataset of claims ("Django 5.2 supports PostgreSQL 14+, says the Django documentation"). In a
    markdown vault each claim is a readable line in a file, with its source URL next to it.
  - You can inspect the store on GitHub without installing anything, e.g. [`data/store/Release/django-3.2.md`](data/store/Release/django-3.2.md).
  - You can review it in a pull request. Correcting a compatibility fact is a one-line PR.
  - A saved plan is also browsable: each step is a node whose `BECAUSE` links point at the releases that force it, e.g.
    the lockstep step [`data/store/Step/priya-shop-plan-7.md`](data/store/Step/priya-shop-plan-7.md).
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

.venv/bin/lockstep stacks                                # three example stacks are in the store
.venv/bin/lockstep status priya-shop                     # what is past end of life
.venv/bin/lockstep why priya-shop django=5.2             # what blocks Django 5.2, and what would unblock it
.venv/bin/lockstep plan priya-shop --until 2027-12-01 -v # the safe order, with reasons and evidence
```

First result: a 12-step plan with one lockstep step, each step explained (see [the example below](#the-plan-for-priya-shop)).

Try it on your own project (a directory, or any public GitHub repo at a ref):

```bash
.venv/bin/lockstep scan testdrivenio/django-on-docker@19554beaf1 --name dod --save   # a real Django repo, June 2020
.venv/bin/lockstep plan dod --until 2027-12-01 --save
.venv/bin/lockstep steps dod
.venv/bin/lockstep done dod 1        # after step 1 is deployed and tested
```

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

- the lockstep chart of each saved plan, and for each step its reasons, `BECAUSE` edges and a live query proving the
  stack after the step is compatible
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
files, and mark the step done."* It loaded the skill, called `lockstep_scan`, `lockstep_status` and
`lockstep_plan` (save), edited `requirements.txt` for step 1 only (`gunicorn==20.0.4` → `23.0.0`), and called
`lockstep_mark_done`. It also flagged that the scanner had treated `psycopg2` as `psycopg2-binary`. That was a real
modeling shortcut, and it is now fixed: `psycopg2` is its own product.

### Cypher worth trying

```bash
.venv/bin/lockstep traps     # upgrades anywhere in the graph that force a lockstep deploy
```

`traps` runs one Cypher query over the whole graph. For consecutive releases `a → b` of any product (or consecutive LTS
releases), it finds libraries that have releases supporting `a` and releases supporting `b`, but no single release
supporting both:

```cypher
MATCH (a:Release)-[:NEXT*1..6]->(b:Release)
WHERE (EXISTS { MATCH (a)-[:NEXT]->(b) })
   OR (a.lts AND b.lts AND NOT EXISTS { MATCH (a)-[:NEXT*1..6]->(m:Release {lts: true})-[:NEXT*1..6]->(b) })
MATCH (p:Product {name: a.product})
MATCH (lib:Product)<-[:RELEASE_OF]-(:Release)-[:REQUIRES]->(p)
WITH DISTINCT a, b, lib
WHERE EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(a) }
  AND EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(b) }
  AND NOT EXISTS { MATCH (a)<-[:COMPATIBLE_WITH]-(r:Release)-[:COMPATIBLE_WITH]->(b) WHERE r.product = lib.name }
RETURN a.product AS product, a.cycle AS from, b.cycle AS to, lib.name AS library
```

Today it finds Django 3.2 → 4.2 and 4.1 → 4.2 with Django REST framework, and Node.js 17 → 18 with node-sass. The
explorer's Cypher console has this query and five more as one-click samples.

### Rebuild the graph from the public sources

```bash
.venv/bin/lockstep fetch     # endoflife.date, PyPI, npm, Launchpad, sources.debian.org, Django docs → data/raw/
.venv/bin/lockstep build --plans --until 2027-12-01   # data/raw/ → data/store/ (works offline from the committed data/raw/)
```

Add a product by adding a few lines to [`data/catalog.yml`](data/catalog.yml).

### Tests

```bash
.venv/bin/pip install pytest && .venv/bin/pytest -q
```

The tests cover graph facts, the `why` query, the scanner, saving a plan and marking steps done, and an MCP round trip.
For all three example stacks they also re-check every intermediate stack of the plan with an independent Cypher query
against the store; any pair resting on an `UNDECLARED` edge must be flagged by the step that introduces it. If Node.js
is installed, they run the browser planner parity check too (12 tests in all).

## Where the data lives

- **`data/store/`**: the persistent Relate store, a markdown-vault directory. `Release/`, `Product/`, `Stack/`, `Plan/` and
  `Step/` hold one file per node. `.relate/` holds Relate's manifest, schema and write-ahead log. Open it with
  `relate -d data/store`, or with `relate.connect("data/store")` in Python.
- `data/raw/`: the cited extracts of every public API response the graph is built from, with retrieval timestamps.
- `data/curated/`: the two facts that registries get wrong, each with its source: node-sass's real Node.js support matrix
  (from its README) and webpack 4's Node.js 16 ceiling (from webpack issue #14532).
- `data/catalog.yml`: which products the graph covers.
- `examples/`: the three example stacks. `priya-shop` is an illustrative 2020 VM deployment. The other two were scanned
  from real public repos as they were in 2020 and 2021: `testdrivenio/django-on-docker@19554beaf1` and
  `wagtail/bakerydemo@7803f451d2`.

---

## For judges

| Criterion | Where to look |
|---|---|
| Relate and connected context | The product is the graph: compatibility, shipping and succession edges with evidence ([How it uses Relate](#how-it-uses-relate)). `why` is a multi-hop Cypher path (target → `REQUIRES` → product ← stack's release ← `SHIPS` from the OS). Plans live in the graph as `Step` nodes with `BECAUSE` edges. Relate runs as Python embedded, the CLI, MCP (`relate serve --mcp`) and WebAssembly. |
| Functionality and completeness | Scan → status → why → plan → save → step-by-step `done`, from the CLI, MCP, a Claude Code skill and the browser. Tested against two real old repos (`testdrivenio/django-on-docker@19554beaf1`, `wagtail/bakerydemo@7803f451d2`), including a case where the honest answer is "test this pair". |
| Usefulness | Every app ages onto end-of-life releases. The hard part, and the part coding agents fail at, is the order. See [the plan for priya-shop](#the-plan-for-priya-shop). |
| Documentation and reproducibility | Clone, `pip install -e .`, and run: no keys, no network, the store is in the repo. `lockstep fetch && lockstep build` rebuilds everything from public sources. |
| Creativity | Upgrades as a walk through compatible stack states; *lockstep* steps found by the search; OS-provided runtimes that move only with their OS. |

## The plan for priya-shop

`lockstep plan priya-shop --until 2027-12-01` (goal: nothing past end of life before 2027-12-01, no deprecated packages):

| # | Step | Why now |
|---|---|---|
| 1 | Gunicorn 20.0 → 23.0 | Gunicorn 20.0.4 declares Python 3.6–3.8, and Python 3.10 arrives in step 5 |
| 2 | Celery 5.0 → 5.5 | Celery 5.0.5 declares Python 3.6–3.8 |
| 3 | psycopg2-binary 2.8 → 2.9.10 | psycopg2-binary 2.8.6 has no Python 3.10 wheel; 2.9.10 has wheels for 3.8 to 3.13, so it fits both sides of step 5 |
| 4 | DRF 3.12 → 3.14 | DRF 3.12.4 declares Python up to 3.9 |
| 5 | **Ubuntu 20.04 → 22.04** (Python 3.8 → 3.10, PostgreSQL 12 → 14) | Ubuntu 20.04 is past end of life; upgrades go one LTS at a time |
| 6 | Pillow 8.4 → 12.3 | Pillow 8.4.0 has no Python 3.12 wheel, and Python 3.12 arrives in step 9 |
| 7 | **Django 3.2 → 4.2, in lockstep with DRF 3.14 → 3.17** | DRF 3.14 does not declare Django 4.2, and DRF 3.17 does not declare Django 3.2: neither can go first |
| 8 | Django 4.2 → 5.2 | Django 4.2 reached end of life on 2026-04-07 |
| 9 | Ubuntu 22.04 → 24.04 (Python 3.10 → 3.12, PostgreSQL 14 → 16) | Ubuntu 22.04 reaches end of life before the goal date |
| 10 | webpack 4 → 5 | webpack 4 fails on Node.js 17+ ([webpack#14532](https://github.com/webpack/webpack/issues/14532)) |
| 11 | Replace node-sass 4 with sass 1.99 | node-sass is deprecated, and no release supports Node.js 21+ |
| 12 | Node.js 14 → 24 | Node.js 14 reached end of life on 2023-04-30 |

## How the planner works

1. One Cypher query per relationship type pulls the compatibility subgraph around the stack's products out of Relate.
2. A small constraint search picks the end state. The OS, runtimes, databases and frameworks take the smallest jump
   that is supported on the goal date, and every pair of releases in the end state must be compatible.
3. A* search over stack states toward that end state. A move is one deploy: bump one component, step the OS to its next
   LTS (which also moves every runtime the stack takes from the OS), or replace a deprecated product. A state is valid
   when every `REQUIRES` edge between its releases is met by a `COMPATIBLE_WITH` edge, or the two releases already run
   together today.
4. When a bump breaks an edge that only a simultaneous bump can fix, the move carries both: a **lockstep** step. A
   lockstep costs as much as ten deploys, so it appears only when nothing else works. The heuristic spots such
   unavoidable locksteps in advance (no chain of releases bridges the gap), which keeps the search fast.
5. If no end state is compatible using declared support only, the planner allows `UNDECLARED` edges: a package whose
   requirements allow a newer release that its classifiers don't declare. Each step that relies on one is marked
   **TEST**, and the plan says which pair to test, or which package to replace.
6. Products that share no edges (the Python server and the Node.js frontend build) are planned as separate tracks.
7. Each step is explained by replaying the plan: if this release had stayed, which later step would have broken which edge?
8. `--save` writes the plan into the graph as `Step` nodes. `lockstep done` marks a step done and moves the stack's `USES` edges.

Example of point 5, from the real `wagtail/bakerydemo` (2021): django-storages has no release that declares Django 5.2,
because its newest release, 1.14.6, declares Django up to 5.1. So the 15-step plan ends with *"Step 15 · Django 4.2 →
5.2 · TEST: django-storages 1.14.6 does not declare Django 5.2 … but its requirements allow it"*.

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
| `UNDECLARED` (a separate edge type) | the package's requirements allow the release, but its classifiers stop earlier. Used only when nothing declared works, and always flagged |

Pairs that already run together in your stack count as compatible even if no edge vouches for them;
`lockstep status` lists them.

## Credits

Built by Xin Wan, with Claude (Anthropic) as AI teammate, for the Relate by Neo4j Hackathon (December 2026).
Claude Code (Claude Opus) wrote most of the code with Xin, and a Claude Code run (Sonnet) served as the test agent.
Data: [endoflife.date](https://endoflife.date), [PyPI](https://pypi.org), [npm](https://www.npmjs.com),
[Launchpad](https://launchpad.net), [sources.debian.org](https://sources.debian.org), [Django documentation](https://docs.djangoproject.com).
Graph engine: [Relate](https://relatedb.ai) by Neo4j. License: MIT.
