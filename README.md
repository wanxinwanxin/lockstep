# Lockstep

**The upgrade order your stack can actually take, and the Relate graph path that explains every step.**

Dependabot and the pip/npm resolvers pick an end state. Lockstep plans the path, **the order of deploys in which every
stack in between still works**, and the Relate graph explains each step.

| [![Demo video, 1 min 53 s, narrated: click to watch](docs/img/video-thumb.png)](video/demo.mp4) | [![The explorer: click a step, see the graph behind it](docs/img/explorer.gif)](https://wanxinwanxin.github.io/lockstep/?step=2) |
|---|---|

## In one minute

**What it does.** Point it at a project (a folder, or `owner/repo` on GitHub). It reads the versions you run, plans
the fewest deploys to supported releases, and says what each deploy rests on: pairs the packages declare compatible,
or a badge (BREAKING, MAJOR, TEST, UNVERIFIED, BLOCKED) saying what to test. `check` then installs and imports each
deploy and starts your app there.

**Three commands** (no keys, no server; Python 3.10+; `check` takes up to about 1.1 GB of memory, more while it
compiles a package from source, and leaves a package cache you can delete: [where](#where-the-data-lives)):

```bash
git clone --depth 1 https://github.com/wanxinwanxin/lockstep && cd lockstep && python3 -m venv .venv && .venv/bin/pip install -e .
```

| Command | What you get |
|---|---|
| `.venv/bin/lockstep plan priya-shop --until 2027-12-01` | 14 deploys for a 2020 Django app, each with a `do:` line |
| `.venv/bin/lockstep prove priya-shop` | Relate checks every saved step, one Cypher query each (140 edges, none unmet) |
| `.venv/bin/lockstep check owner/repo` | your repo: scan, plan, install and import each deploy, start your app ([what to expect](docs/limits.md)) |

> **What to expect on your repo** (`lockstep check owner/repo`):
> - **Time:** a median of 113 s per repo on a 2-core machine in the last claim sweep: planning first (longer on big stacks and on a busy machine), then installs, none started after 10 minutes.
> - **Memory and disk:** up to about 1.1 GB of memory, more while a package compiles from source; a venv per step in your temporary folder, removed when it ends.
> - **Safe:** no badge, and verify installed the deploy, imported every package and started your app there. It doesn't run your tests.
> - **Unverified:** no badge, but verify couldn't start your app there (a Python uv can't provide, a pin this machine can't build, a setting your app needs): test it as you would a flagged deploy.
> - **Flagged:** any badge (BREAKING, MAJOR, TEST, UNVERIFIED, BLOCKED) says what to test before that deploy.

Or no install at all: [the explorer](https://wanxinwanxin.github.io/lockstep/?step=3) runs Relate in your tab (click
**Ask the graph**). The judging checklist: [For judges](#for-judges).

**Headline numbers.**
- **71 of 71**: CI deploys every planned stack of four real repos and runs the app ([evidence](#evidence)).
- **0 false claims among the 45 deploys it left without a badge**, of 268 on 22 of 23 repos (one not completed:
  stopped twice by the memory guard) in the eleventh claim sweep (Dec 9, on today's code): verify started the app at
  12 of them (**safe**). These repos have been tuned on since their first contact, the tenth claim sweep (Dec 8),
  which found **1 false claim among 55**: a Python the scan assumed where a pin has no wheel (opencv-python 4.4.0.44
  on 3.10), fixed in `1695b76`. The original 20 alone: 0 false claims among 32, 12 safe (first contact: 1 among 38).
  The other 223 carry a badge: test them ([what to expect](docs/limits.md)).
- **0 of 104** stacks unresolvable when Claude Code planned with Lockstep, against 4 of 69 without. Its first run with
  Lockstep had 0 of 102 unresolvable, but 7 of 102 with an edge today's graph calls broken; the re-run, 0 of 104 for
  both ([agent eval](experiments/agent-eval/RESULTS.md)).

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

### What the output means

[![The DRF 3.15.1 bridge as Lockstep draws it: step 3 moves DRF to 3.15.1, which runs with Python 3.8 and Django 3.2; DRF 3.12, DRF 3.15.2 and Django 4.0 are ruled out](docs/img/bridge-graph.png)](https://wanxinwanxin.github.io/lockstep/?step=3)

*Step 3 of the example plan, drawn from the graph: DRF 3.15.1 runs with Django 3.2 and the next Django releases, so it
is the bridge; DRF 3.15.2 (it dropped Django 3.2) and staying on DRF 3.12 (no Django 4.0) are ruled out. It crosses DRF
3.14, a breaking release (it removed `serializers.NullBooleanField`), so the plan makes it a deploy of its own, flagged
BREAKING with that note: "your code may have to change; test this step".*

Each step is one deploy, with a `do:` line giving the exact requirement lines to change (`do: pin django==4.2.30
sqlparse>=0.3.1`). It is *declared compatible* (every pair it changes is vouched for by the packages' metadata or a cited
curated fact) or carries a badge:

| Badge | Means |
|---|---|
| **BREAKING** | crosses an API-changing release; the migration notes are linked |
| **MAJOR** | a new major version with no migration notes in the graph: read the changelog |
| **TEST** | support nobody declared (an undeclared pair, or a pin outside the graph that says nothing): test it |
| **UNVERIFIED** | moves from a version older (or newer) than the graph covers: nothing is known either way |
| **BLOCKED** | `uv pip compile` can't install the step with your other pins; it names the pin |

**LOCKSTEP** is a label, not a badge: those packages must change in one deploy, an order, not a risk. Declared is the
packages' word, not a proof. Past the graph, every step is checked against your own pins (their PyPI metadata, and
`uv pip compile` on the whole set), and `check` installs each step in a throwaway venv, imports every package and
starts your app there (Django: settings, urls, system checks and template tags, then every migration and every module
of your own apps imported; Flask: the app created and every module of its package imported; no database is migrated
and no page rendered). `check` calls a deploy **safe** only when it has no badge and verify started the app there; a
deploy with no badge where verify couldn't start the app is **unverified**. Definitions and examples: [How Lockstep
plans](docs/planner.md#step-flags).

### Evidence

- **Proof by installing** ([results](proof/RESULTS.md)): CI deploys every planned stack of four real repos on the official
  `python:<version>` image with a `postgres:<version>` service and runs the app: **71 of 71**.
- **Agent eval** ([results](experiments/agent-eval/RESULTS.md)): Claude Code (Sonnet) planned 6 old projects with and
  without Lockstep, checked by a script with no LLM: without, 4 of 69 stacks don't resolve and 29 Django or Wagtail
  feature releases are skipped; with, 0 of 104 and 0.
- **Coverage** ([coverage](docs/coverage.md)): the graph plans 47% of the packages 12 real repos pin, 44% on 6 it wasn't
  tuned on; the rest stay at your pins and are checked at each step.

## How it uses Relate

- **Who does what.** Relate finds what is possible: one Cypher query per relationship type pulls the compatibility
  subgraph around the stack, and `why`, bridge releases and `traps` are queries over the whole graph. Python orders it:
  an A* search over stack states, because Cypher has no heuristic search and the deploy orders are too many to
  enumerate in a query. Relate proves every step: `lockstep prove priya-shop` rebuilds the stack after each saved step
  from its `Step` nodes and runs one Cypher query per step, which checks every `REQUIRES` edge between the step's
  releases against a `COMPATIBLE_WITH` edge ([the query](docs/cypher.md#prove-a-plan)). CI runs it on the six example
  plans (1,111 edges over 90 steps, none unmet), and the explorer runs the same check live on each step.
- **Mode:** directory, using Relate's **markdown-vault** snapshot codec (`data/store/`). Every node is a markdown file
  and every relationship is a wikilink in its frontmatter.
- **Why this mode:**
  - The graph *is* a dataset of claims ("Django 5.2 supports PostgreSQL 14+, says the Django documentation"). In a
    markdown vault each claim is a readable line in a file, with its source URL next to it.
  - You can inspect the store on GitHub without installing anything, e.g. [`data/store/Release/django-3.2.md`](data/store/Release/django-3.2.md).
  - You can review it in a pull request. Correcting a compatibility fact is a one-line PR.
  - A saved plan is also browsable: each step is a node whose `BECAUSE` links point at the releases that force it, e.g.
    the step with the DRF bridge [`data/store/Step/priya-shop-plan-3.md`](data/store/Step/priya-shop-plan-3.md).
  - A directory, unlike `:memory:`, persists. Plans and progress (`lockstep done`) survive between agent sessions.
- **What the graph models:**

  | Node | What it is |
  |---|---|
  | `Product` | 300 products: Ubuntu, Debian, Python, Node.js, PostgreSQL, MySQL, MariaDB, Django, and 292 PyPI/npm packages picked by rule from what real apps pin, including the 100 most-downloaded Django and Flask plugins ([coverage](docs/coverage.md)). 4,301 releases, 63,589 `COMPATIBLE_WITH`, 30,926 `UNDECLARED` and 86 `FAILS_WITH` edges (`FAILS_WITH`: pairs that failed to import when installed together). Requirements come from PyPI's JSON API, or from the wheel's own METADATA where the API shows none. The browser explorer loads a subset, the 46 core products and the example stacks (807 releases, 8,606 `COMPATIBLE_WITH`), so it opens in about 4 s; the CLI and MCP use the whole graph |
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

Built and tested with Relate 1.5.0 (pinned). Prerequisites: Python 3.10+ and git. No API keys, no LLM, no server: the
graph is in the repo, and planning works offline (online, each step is also checked against your pins on PyPI and with
uv; offline, or with `--no-check`, the plan says those checks didn't run).

```bash
git clone --depth 1 https://github.com/wanxinwanxin/lockstep && cd lockstep   # about 100 MB
python3 -m venv .venv && .venv/bin/pip install -e .     # installs relate-db 1.5.0 (Relate's Python package, pinned)

.venv/bin/lockstep stacks                                # six example stacks are in the store
.venv/bin/lockstep status priya-shop                     # what is past end of life
.venv/bin/lockstep why priya-shop django=5.2             # what blocks Django 5.2, and what would unblock it
.venv/bin/lockstep plan priya-shop --until 2027-12-01 -v # the order, with reasons and what the packages declare
.venv/bin/lockstep prove priya-shop                      # Relate checks every saved step
```

These don't change any file. On your own project (a directory, or a public GitHub repo at a ref), one command that
leaves the store as it is:

```bash
.venv/bin/lockstep check owner/repo        # scan, plan, install and import each step; a short summary
```

`testdrivenio/flask-on-docker@957eb97a1c` takes about 2 min the first time (uv fills its cache) and about a minute
after ([its output](docs/planner.md#installed-and-imported-lockstep-verify)). A `lockstep.yml` in the project, or
`--exclude a,b` and `--set nodejs=14` on the command line, tunes what the scan reads. An app that needs a variable to
start (bookwyrm reads `DOMAIN`) gets it with `--env DOMAIN=example.org` (repeatable), given only to the app's start;
`check` names the variable it found missing and never invents a value. A Flask app it doesn't find (searx starts
`searx/webapp.py` from `uwsgi.ini`) is named with `--app searx/webapp.py:app`, as a Django settings module is with
`--settings`. It starts the app with the project's example
env file when there is one (`.env.example`, or a per-environment one such as `.env.dev.example`, a development one
first; never a plain `.env`), and its `Env:` line names the file. `lockstep scan … --save`, `plan
--save`, `steps` and `done` keep a plan and your progress in the store ([how](docs/planner.md)). Scanning GitHub uses its
API (60 requests an hour without a token; set `GITHUB_TOKEN` for more), and past that reads the repository's archive.

**Honest limits** ([in full](docs/limits.md)). In the eleventh claim sweep (Dec 9, on today's code; 22 of 23 repos,
one not completed: stopped twice by the memory guard), the plan put no badge on 45 of 268 deploys: verify started the
app at 12 (**safe**), 0 failed for a cause the plan brought (**0 false claims**; on first contact, the tenth run, Dec
8: 1 among 55), 8 fail the way an earlier flagged deploy already did, and 25 are unverified: on Python 3.6–3.7, which
uv has no download of and this machine doesn't have (9), where the stack as it is already fails or doesn't install
here (3), where this machine can't build or install a pin (9), or where the app didn't start for reasons of its own:
an environment variable, its own code (4). The other 223 carry a badge, mostly TEST ([claim
sweep](docs/try-other-repos.md#claim-sweep)). These 23 repos have been tuned on since that first contact, whose false
claim (a Python the scan assumed where a pin has no wheel) is fixed in `1695b76`. Starting the app isn't running its
tests: a deploy where the app starts can still fail them, which is what MAJOR warns about.

- **Run time.** On a 2-core machine, a full `check` (plan, then install and start each deploy) took a median of 113 s on
  the eleventh claim sweep's repos (22 runs, Dec 9; 37 s to 554 s; the heaviest, which the memory guard stopped,
  isn't among them). The Dec 7 crash sweep's median, 63 s (33 finished runs
  of its 32 repos), counts repos with little or nothing the graph covers, which finish in seconds.
  `check` starts no new install after 10 minutes
  (`--time-limit`) and reports the steps checked so far; the plan itself is printed before the installs start. The limit
  doesn't cut planning short: on the biggest stacks the plan alone takes longer (getredash/redash, 54 components: 843 s
  in all in the Dec 7 crash sweep, so no step was installed), and the `Limit:` line says so.
- **What the scan can't see, it says.** A range with no upper bound is read at the line the plan starts from and pinned
  there; with no Python named (`FROM python:alpine3.6`, `python:slim`, or none at all), it assumes the newest every
  pin runs on, no newer than the commit's date, or, when no Python runs every pin, the one the most pins run on,
  naming the rest, and says so atop the plan and on check's Scan: line (`--set python=<version>`); versions outside the graph are
  moved into it first, flagged UNVERIFIED, never dropped.
- **What verify can't check, it says.** uv has no Python 3.6 or 3.7 for any platform, a pin may not build on this
  machine, an app may need its own settings or database server: each is "not checked here", never a pass. It doesn't
  run your tests.
- **JavaScript apps get less**: Node.js and the tools with an end of life are planned; verify checks Python packages only.

**In the browser:** https://wanxinwanxin.github.io/lockstep/: Relate's WebAssembly build (`@relate/relate-wasm` 1.5.0,
vendored) runs the same Cypher in your tab: the plan, each step's `BECAUSE` edges drawn as a graph, "why can't this stack
move to…", a Cypher console, and **Plan in this tab** for your own versions (`web/planner.js`, kept identical to the
Python planner by a parity test).

**For coding agents:** `.mcp.json` registers Lockstep's MCP server (ten tools) and Relate's own (`relate serve --mcp`,
read-only; it needs the `relate` CLI: `sh scripts/install_relate_cli.sh`). The skill in `.claude/skills/lockstep/` says
when and how to use it ([Lockstep for coding agents](docs/agents.md)).

**Tests:** `.venv/bin/pip install pytest && .venv/bin/pytest -q` (173 tests, offline, about 6 minutes on a quiet machine
and 16 on a busy one; CI runs them on every push). **Rebuild from the public sources:** `.venv/bin/lockstep fetch &&
.venv/bin/lockstep build --plans --until 2027-12-01` (the build alone works offline and reproduces the committed store).

## Where the data lives

- **`data/store/`**: the persistent Relate store, a markdown-vault directory, one file per node (`Release/`, `Product/`,
  `Stack/`, `Plan/`, `Step/`; `.relate/` holds the manifest, schema and log). Open it with
  `relate.connect("data/store", read_only=True)` from Python, or `relate -d data/store --read-only "MATCH (r:Release)
  RETURN count(r)"` with the CLI.
- `data/raw/`: the cited extracts of every public API response the graph is built from, with retrieval timestamps.
- `data/curated/`: cited facts the registries get wrong (node-sass's real Node.js matrix, webpack 4's Node.js ceiling,
  Werkzeug 2.1 with the Flask extensions that import `safe_str_cmp`, …, each checked in the wheels), and
  `breaking.yml`: 51 releases that change an API, each with its migration notes.
- `data/catalog.yml`: which products the graph covers. `examples/`: the six example stacks (four scanned from real public
  repos, two illustrative).
- **Outside the clone**, `check`, `plan` and `verify` keep caches you can delete at any time: `~/.cache/lockstep/` (PyPI
  metadata, resolver results, and one uv cache per Python for `verify`, which grows with every repo checked: a week of
  sweeps, a few hundred runs, left 23 GB on our test machine; `rm -rf ~/.cache/lockstep` removes it) and the Python builds
  uv downloads (`~/.local/share/uv/python`, about 80–100 MB each; `uv python uninstall --all`, if nothing else of yours
  uses them).
- **While a run lasts**, `check` and `verify` work in your temporary folder (`$TMPDIR`, else `/tmp`): `lockstep-check-*`
  (the copy of the store `check` plans on), `lockstep-verify-*` (a venv per step: hundreds of MB for a small app, a GB
  or two for a large one) and `lockstep-project-*` (your repo's code, to start the app). Each run removes its own when
  it ends, Ctrl-C included; a run killed outright (`kill -9`, the out-of-memory killer) leaves them, and
  `rm -rf "${TMPDIR:-/tmp}"/lockstep-*` removes them when no lockstep is running. Set `TMPDIR` to put them on a bigger
  disk.

---

## For judges

| Criterion | Where to look |
|---|---|
| Relate and connected context | The product is the graph: compatibility, shipping and succession edges with evidence ([How it uses Relate](#how-it-uses-relate)). `why` is a multi-hop Cypher path (target → `REQUIRES` → product ← stack's release ← `SHIPS` from the OS). Bridge releases are a two-hop pattern; `traps` is one query over the whole graph. Plans live in the graph as `Step` nodes with `BECAUSE` edges, and `lockstep prove` checks every saved step with one Cypher query per step (CI runs it on all six plans). Relate runs as Python embedded, the CLI, MCP (`relate serve --mcp`) and WebAssembly. |
| Functionality and completeness | Scan → status → why → plan → save → step-by-step `done`, from the CLI, MCP, a Claude Code skill and the browser; `lockstep check owner/repo` for your own repo. **CI deploys every planned stack of four real repos and runs it: 71 of 71** (what the 71 are: [Evidence](#evidence)). Every step is also checked against the project's own pins with `uv pip compile`, and `verify` installs and imports each one. 173 tests. 62 cold repos in two crash sweeps (30 on Dec 3, 32 on Dec 7): [crash sweep](docs/try-other-repos.md#crash-sweep); twenty-three more, claims against app starts: [claim sweep](docs/try-other-repos.md#claim-sweep). |
| Usefulness | Every app ages onto end-of-life releases; the hard part is the order and the bridge releases (DRF 3.15.1, not 3.15.2). Every step says what it rests on: breaking releases (NumPy 2, pydantic 2, Python 3.12, …) with migration notes, versions outside the graph flagged, never dropped. Measured with Claude Code: without Lockstep, 4 of 69 stacks don't resolve and 29 feature releases are skipped; with it, 0 of 104 and 0 ([agent eval](experiments/agent-eval/RESULTS.md)). |
| Documentation and reproducibility | Use case first, then how it uses Relate, setup, and where the data lives. Clone, `pip install -e .`, and run: no keys, the store is in the repo, planning works offline. `lockstep fetch && lockstep build` rebuilds everything from public sources. |
| Creativity | Upgrades as a walk through compatible stack states; bridge releases and *lockstep* steps found by the search; OS-provided runtimes that move only with their OS; `UNDECLARED` support flagged as TEST. |

## Documentation

- [How Lockstep plans](docs/planner.md): step flags, the example plan in full, the search, evidence levels
- [What to expect on repos it hasn't seen](docs/limits.md): run time, what is planned, what verify checks, known limits
- [Try it on other repos](docs/try-other-repos.md): the claim and crash sweeps, repo by repo
- [Proof by installing](proof/RESULTS.md), the [agent eval](experiments/agent-eval/RESULTS.md), [coverage](docs/coverage.md)
- [History](docs/history.md): earlier runs of the proof and the agent eval, and what each one changed
- [Lockstep for coding agents](docs/agents.md), [Cypher worth trying](docs/cypher.md)

## Credits

Built by Xin Wan, with Claude (Anthropic) as AI teammate, for the Relate by Neo4j Hackathon (December 2026).
Claude Code (Claude Opus) wrote most of the code with Xin, and a Claude Code run (Sonnet) served as the test agent.
Data: [endoflife.date](https://endoflife.date), [PyPI](https://pypi.org), [npm](https://www.npmjs.com),
[Launchpad](https://launchpad.net), [sources.debian.org](https://sources.debian.org), [Django documentation](https://docs.djangoproject.com).
Graph engine: [Relate](https://relatedb.ai) by Neo4j. License: MIT.
