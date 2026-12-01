# Lockstep

**The upgrade order your stack can actually take, and the Relate graph path that explains every step.**

**Live explorer, with Relate running in your browser tab (WebAssembly, nothing to install): https://wanxinwanxin.github.io/lockstep/**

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
- DRF 3.12 does not declare Django 4.2, and DRF 3.15 requires Django 4.2 or newer. Neither can move first, so the two
  have to change **in lockstep**, in the same deploy.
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
    [`data/store/Step/priya-shop-plan-4.md`](data/store/Step/priya-shop-plan-4.md).
  - A directory, unlike `:memory:`, persists. Plans and progress (`lockstep done`) survive between agent sessions.
- **What the graph models:**

  | Node | What it is |
  |---|---|
  | `Product` | Ubuntu, Debian, Python, Node.js, PostgreSQL, Django and 18 PyPI/npm packages |
  | `Release` | one release line (Django 4.2, Python 3.12, Ubuntu 24.04, webpack 5 …), with release date, end-of-life date, latest patch |
  | `Stack` | an application: the releases it `USES`, and whether each comes from the OS packages or is installed by the app |
  | `Plan`, `Step` | a saved upgrade plan; each step `MOVES` releases forward, `BECAUSE` of other releases, `THEN` the next step |

  | Relationship | Meaning | Source |
  |---|---|---|
  | `(Release)-[:REQUIRES {spec, evidence, source}]->(Product)` | a release declares a constraint on a product | PyPI wheels, classifiers, `requires_python`, `requires_dist`; npm `engines`; Django docs |
  | `(Release)-[:COMPATIBLE_WITH {evidence, source}]->(Release)` | the constraint holds for that concrete release | derived from the line above |
  | `(OS Release)-[:SHIPS {package}]->(Release)` | Ubuntu 22.04 ships Python 3.10 and PostgreSQL 14 | Launchpad, sources.debian.org |
  | `(Release)-[:NEXT]->(Release)` | the next release line of the same product | endoflife.date, registries |
  | `(Product)-[:REPLACED_BY]->(Product)` | node-sass is deprecated in favour of sass | npm, project README |
  | `(Stack)-[:USES {provided_by}]->(Release)` | what an app runs on | `lockstep scan` |

## Setup and run

Prerequisites: Python 3.10+ and git. No API keys, no LLM, no server, and no network after the clone: the graph is in the repo.

```bash
git clone https://github.com/wanxinwanxin/lockstep && cd lockstep
python3 -m venv .venv && .venv/bin/pip install -e .     # installs relate-db (Relate's Python package)

.venv/bin/lockstep stacks                                # two example stacks are in the store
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

### For coding agents (MCP)

`.mcp.json` registers two MCP servers for Claude Code (or any MCP host) opened in this folder:

- `lockstep`: the domain tools `lockstep_scan`, `lockstep_status`, `lockstep_why`, `lockstep_plan`, `lockstep_steps`,
  `lockstep_mark_done` and `lockstep_cypher`.
- `relate`: Relate's own MCP server (`relate serve --mcp stdio --database data/store --read-only`) for raw Cypher.

Use them from anywhere with `claude mcp add lockstep -- /path/to/lockstep/.venv/bin/lockstep mcp`.
The server tells the agent to scan, plan, and then do one step at a time, marking each step done after its tests pass,
so the plan and its progress live in the graph across sessions.

### Rebuild the graph from the public sources

```bash
.venv/bin/lockstep fetch     # endoflife.date, PyPI, npm, Launchpad, sources.debian.org, Django docs → data/raw/
.venv/bin/lockstep build --plans --until 2027-12-01   # data/raw/ → data/store/ (works offline from the committed data/raw/)
```

Add a product by adding a few lines to [`data/catalog.yml`](data/catalog.yml).

## Where the data lives

- **`data/store/`**: the persistent Relate store, a markdown-vault directory. `Release/`, `Product/`, `Stack/`, `Plan/` and
  `Step/` hold one file per node. `.relate/` holds Relate's manifest, schema and write-ahead log. Open it with
  `relate -d data/store`, or with `relate.connect("data/store")` in Python.
- `data/raw/`: the cited extracts of every public API response the graph is built from, with retrieval timestamps.
- `data/curated/`: the two facts that registries get wrong, each with its source: node-sass's real Node.js support matrix
  (from its README) and webpack 4's Node.js 16 ceiling (from webpack issue #14532).
- `data/catalog.yml`: which products the graph covers.
- `examples/`: the two example stacks.

---

## The plan for priya-shop

`lockstep plan priya-shop --until 2027-12-01` (goal: nothing past end of life before 2027-12-01, no deprecated packages):

| # | Step | Why now |
|---|---|---|
| 1 | Gunicorn 20.0 → 23.0 | Gunicorn 20.0.4 declares Python 3.6–3.8, and Python 3.10 arrives in step 5 |
| 2 | Celery 5.0 → 5.5 | Celery 5.0.5 declares Python 3.6–3.8 |
| 3 | psycopg2-binary 2.8 → 2.9.10 | psycopg2-binary 2.8.6 has no Python 3.10 wheel; 2.9.10 has wheels for 3.8 to 3.13, so it fits both sides of step 5 |
| 4 | DRF 3.12 → 3.14 | DRF 3.12.4 declares Python up to 3.9 |
| 5 | **Ubuntu 20.04 → 22.04** (Python 3.8 → 3.10, PostgreSQL 12 → 14) | Ubuntu 20.04 is past end of life; upgrades go one LTS at a time |
| 6 | **Django 3.2 → 4.2, in lockstep with DRF 3.14 → 3.17** | DRF 3.14 does not declare Django 4.2, and DRF 3.17 does not declare Django 3.2: neither can go first |
| 7 | Django 4.2 → 5.2 | Django 4.2 reached end of life on 2026-04-07 |
| 8 | Pillow 8.4 → 12.3 | Pillow 8.4.0 has no Python 3.12 wheel, and Python 3.12 arrives in step 9 |
| 9 | Ubuntu 22.04 → 24.04 (Python 3.10 → 3.12, PostgreSQL 14 → 16) | Ubuntu 22.04 reaches end of life before the goal date |
| 10 | Replace node-sass 4 with sass 1.99 | node-sass is deprecated, and no release supports Node.js 21+ |
| 11 | webpack 4 → 5 | webpack 4 fails on Node.js 17+ ([webpack#14532](https://github.com/webpack/webpack/issues/14532)) |
| 12 | Node.js 14 → 24 | Node.js 14 reached end of life on 2023-04-30 |

## How the planner works

1. One Cypher query per relationship type pulls the compatibility subgraph around the stack's products out of Relate.
2. A* search over stack states. A move is one deploy: bump one component, step the OS to its next LTS (which also moves
   every runtime the stack takes from the OS), or replace a deprecated product. A state is valid when every `REQUIRES`
   edge between its releases is met by a `COMPATIBLE_WITH` edge, or the two releases already run together today.
3. When a bump breaks an edge that only a simultaneous bump can fix, the move carries both: a **lockstep** step. Lockstep
   steps cost more, so they appear only when no safe order of single moves exists.
4. Products that share no edges (the Python server and the Node.js frontend build) are planned as separate tracks.
5. Each step is explained by replaying the plan: if this release had stayed, which later step would have broken which edge?
6. `--save` writes the plan into the graph as `Step` nodes. `lockstep done` marks a step done and moves the stack's `USES` edges.

## Evidence levels

Every `COMPATIBLE_WITH` edge says how it is known:

| evidence | meaning |
|---|---|
| `wheel` | PyPI has a CPython wheel for that Python version (binary packages: no wheel, no install) |
| `classifier` | the package declares `Programming Language :: Python :: 3.x` / `Framework :: Django :: x.y` |
| `requires_python`, `requires_dist` | the release metadata's version specifiers |
| `engines` | npm `engines.node` |
| `django-docs` | the Django release's database notes ("Django supports PostgreSQL 14 and higher") |
| `readme-matrix`, `issue-tracker` | curated, cited facts the registries get wrong |

Pairs that already run together in your stack count as compatible even if no edge vouches for them;
`lockstep status` lists them.

## Credits

Built by Xin Wan, with Claude (Anthropic) as AI teammate, for the Relate by Neo4j Hackathon (December 2026).
Data: [endoflife.date](https://endoflife.date), [PyPI](https://pypi.org), [npm](https://www.npmjs.com),
[Launchpad](https://launchpad.net), [sources.debian.org](https://sources.debian.org), [Django documentation](https://docs.djangoproject.com).
Graph engine: [Relate](https://relatedb.ai) by Neo4j. License: MIT.
