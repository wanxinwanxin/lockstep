# Try it on other repos

Seven real repos from 2020–21, scanned the way you would scan yours; six get a plan, and PostHog's 75 pins run out of
the planning budget (the plan says so). Each row is the real result of `lockstep scan <repo> --save` and `lockstep plan <name> --until 2027-12-01`, on a copy of the store.

| Repo, as of | What the scan reads | The plan |
|---|---|---|
| **Flask:** `CTFd/CTFd@2.5.0` (June 2020) | 33 components the graph covers (Python 3.7 on Alpine, Flask 1.1, Werkzeug 0.16, itsdangerous 1.1, Flask-SQLAlchemy, Flask-Migrate, Flask-Caching, flask-restx, flask-marshmallow, SQLAlchemy 1.3, boto3, MariaDB 10.4, webpack 4, node-sass, …) | 22 deploys, 22 s (the faster search). A real lockstep: Flask 1.1 → 2.2 needs Werkzeug 2 and itsdangerous 2 in the same deploy, flagged BREAKING (Flask 2.0). One step raises CTFd's own `marshmallow 2.20.2` to `>=3.0.0`, which flask-marshmallow 0.15 requires. uv resolves every step |
| **FastAPI:** `Netflix/dispatch@v20200702` (July 2020) | Python 3.8 on Debian 10, Node.js 12, and the Vue frontend's pinned tools: 15 components. FastAPI, SQLAlchemy, Uvicorn and 15 more are unpinned: listed and left out | 6 deploys, 3 s: Debian 10 → 11 → 12, Node.js 12 → 24, ESLint and Python 3.12 flagged BREAKING; uv resolves every step |
| **Django + Celery:** `PostHog/posthog@1.10.0` (July 2020) | 75 components, including the transitive pins of a pip-compiled requirements file | No plan: an end state exists for the server track, but the search runs out of budget (it stops at the 30 s budget) and says so, suggesting `exclude:` in a lockstep.yml. The resolver adds that PostHog's own 2020 pins don't resolve today: `jedi 0.17.0` needs `parso>=0.7.0`, and it pins 0.6.1 (pip's old resolver let that through) |
| **Express:** `sahat/hackathon-starter@6.0.0` (January 2020) | Node.js 12, Express 4, Mongoose, Passport, Lodash, Moment, Multer, Pug, Mocha, …: 24 components | 3 deploys, 4 s: replace node-sass with Dart Sass first, then Node.js 12 → 24, then ESLint 6 → 10 (BREAKING, and TEST for the major versions with no notes) |
| **Django, with plugins:** `wger-project/wger@2.0` (May 2021) | 22 components, including its Django plugins (crispy-forms, formtools, compressor, cors-headers, filter, …); `~=` and `>=` ranges flagged; Python 3.8 and Node.js 10 from Ubuntu 20.04's apt | In 31 s (the 30 s budget), the last-resort plan: 14 deploys, each Django step TEST, with a note giving `lockstep plan wger --budget 180`. With that budget, in 105 s: 26 deploys, 1 TEST step (no django-storages release declares Django 5.2). The full search ran out of budget with all 8 plugins, so 4 are set aside (cors-headers, crispy-forms, extensions, filter), each with a TEST note naming the release that runs with the end state (before: 14 deploys with every Django step TEST). The resolver finds a real blocker: wger's own `django-recaptcha~=2.0.6` needs Django `<4.0`, so the steps from Django 4.0 on are BLOCKED and name it |
| **Poetry:** `nsidnev/fastapi-realworld-example-app@9f1be60d9e` (February 2021) | `pyproject.toml` carets settled by `poetry.lock`: FastAPI, Uvicorn, pydantic, PyJWT, passlib, alembic, httpx, pytest, mypy, black, …: 15 components | 15 deploys, 3 s, and every step BLOCKED, each naming the pin: the app's own `aiosql 3.2.0` pins `typing-extensions<4` while FastAPI 0.124 needs `>=4.8.0`, and Uvicorn 0.13.3 pins `click==7.*` while black 22.8 needs `click>=8`. Raise aiosql first |
| **Django shop:** `justdjango/django-ecommerce@260952e753` (2020) | 13 components from one `requirements.txt` (Django 2.2, django-allauth 0.39, django-crispy-forms, django-countries, django-debug-toolbar, Pillow, Requests, …); no Python pinned anywhere, so Python 3.8 is assumed (Pillow 6.2 has wheels up to 3.8) and said so | 26 deploys, 13 s: django-allauth 0.39 → 0.54 before Django 3.0 (0.39 declares Django up to 2.2 and imports `django.utils.six`, which 3.0 removed); the Django 4.2 step raises the repo's own `sqlparse 0.2.4` to `>=0.3.1`; crispy-forms 1.7 and countries 5.3 are listed as not checked where they declare no Django versions. uv resolves every step |

## How long planning takes

`lockstep plan <name> --until 2027-12-01`, timed as you would run it (pin checks on, default 30 s budget), on the 12 repos of the coverage measurement, the 6 holdout repos and justdjango/django-ecommerce, one at a time on the build VM (Dec 2). **Median 5.7 s, maximum 41.4 s** (19 repos). The slowest stop at the budget, say which part was cut short, and give the command for a longer search; the time over 30 s is opening the store and the pin checks. Before the budget, the same repos took up to 170 s (wger) and 95 s (flask-realworld, 4 deploys).

| Repo | Plan time | Deploys | Notes |
|---|---|---|---|
| `miguelgrinberg/microblog@a975ef6486` | 2.5 s | 0 | nothing to do |
| `gothinkster/node-express-realworld-example-app@ba04b70c31` | 2.6 s | 1 |  |
| `testdrivenio/django-on-docker@19554beaf1` | 2.8 s | 12 |  |
| `testdrivenio/flask-on-docker@957eb97a1c` | 3.1 s | 9 |  |
| `nsidnev/fastapi-realworld-example-app@9f1be60d9e` | 3.3 s | 15 |  |
| `sahat/hackathon-starter@6.0.0` | 3.4 s | 3 |  |
| `Netflix/dispatch@v20200702` | 3.5 s | 6 |  |
| `mdn/django-locallibrary-tutorial@02132ec8ed` | 4.1 s | 15 |  |
| `healthchecks/healthchecks@v1.19.0` | 5.3 s | 16 |  |
| `testdrivenio/fastapi-tdd-docker@ec51c24ec3` | 5.7 s | 14 |  |
| `justdjango/django-ecommerce@260952e753` | 13.2 s | 26 |  |
| `testdrivenio/flask-react-aws@aa77294b5d` | 18.0 s | 23 |  |
| `wagtail/bakerydemo@7803f451d2` | 20.4 s | 47 | a cold scan of the repo reads 12 components; the committed example plans 7 of them (37 steps) |
| `CTFd/CTFd@2.5.0` | 21.9 s | 22 |  |
| `testdrivenio/django-celery-project@c8d516ac6e` | 29.3 s | 13 |  |
| `wger-project/wger@2.0` | 31.3 s | 14 | cut short at the budget, says so; last-resort plan; `--budget 180` sets plugins aside (26 deploys, 1 TEST step) |
| `gothinkster/flask-realworld-example-app@4b95fb2227` | 34.9 s | 4 |  |
| `PostHog/posthog@1.10.0` | 38.2 s | 3 | cut short at the budget, says so; no order found (out of budget) |
| `taigaio/taiga-back@6.0.0` | 41.4 s | 2 | cut short at the budget, says so; no order found (out of budget) |

Coverage across these and six more repos: [How much of what real repos pin can Lockstep check?](coverage.md)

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
