# Try it on other repos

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
