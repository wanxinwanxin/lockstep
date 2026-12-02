# Try it on other repos

Six real repos from 2020–21, scanned the way you would scan yours. Each row is
the real result of `lockstep scan <repo> --save` and `lockstep plan <name> --until 2027-12-01`, on a copy of the store.

| Repo, as of | What the scan reads | The plan |
|---|---|---|
| **Flask:** `CTFd/CTFd@2.5.0` (June 2020) | 31 components the graph covers (Python 3.7 on Alpine, Flask 1.1, Werkzeug 0.16, itsdangerous 1.1, Flask-SQLAlchemy, Flask-Migrate, flask-restx, SQLAlchemy 1.3, boto3, MariaDB 10.4, webpack 4, node-sass, …); 33 not in the catalog | 19 deploys, 41 s (the faster search). A real lockstep: Flask 1.1 → 2.2 needs Werkzeug 2 and itsdangerous 2 in the same deploy (Flask 2.0's coordinated release). Python goes 3.7 → 3.8 → 3.12 with bridge releases. ESLint 5 is older than the graph: step 1 moves it in, flagged UNVERIFIED |
| **FastAPI:** `Netflix/dispatch@v20200702` (July 2020) | Python 3.8 on Debian 10, Node.js 12, and the Vue frontend's pinned tools (TypeScript, ESLint, Prettier configs, sass-loader, Yarn, …): 15 components. FastAPI, SQLAlchemy, Uvicorn and 15 more are unpinned: listed and left out | 6 deploys, 2 s: Debian 10 → 11 → 12, Node.js 12 → 24, ESLint and Python 3.12 flagged BREAKING; Dart Sass 1.26 (older than the graph) moves in first, UNVERIFIED |
| **Django + Celery:** `PostHog/posthog@1.10.0` (July 2020) | 70 components, including the transitive pins of a pip-compiled requirements file; `black 19.10b0` is a beta from before the graph's Black releases | No plan: a compatible end state exists for the 43-component server track, but the search runs out of its budget (it stops after 2 minutes) and says so, suggesting `exclude:` in a lockstep.yml for pins you don't need planned. Black is left as it is, and steps that move its partners are flagged UNVERIFIED |
| **Express:** `sahat/hackathon-starter@6.0.0` (January 2020) | Node.js 12, Express 4, Mongoose, Passport, Lodash, Moment, Multer, Pug, Mocha, … : 24 components; 45 not in the catalog | 3 deploys, 2 s: replace node-sass with Dart Sass first, then Node.js 12 → 24, then ESLint 6 → 10 (BREAKING) |
| **Ranges:** `wger-project/wger@2.0` (May 2021) | 19 components: `~=` and `>=` ranges flagged with their oldest version; Python 3.8 and Node.js 10 from Ubuntu 20.04's apt; d3 3 and setuptools 18.5 are older than the graph | 28 deploys, 39 s. A real lockstep: no django-extensions release declares Django 5.0, so it moves 3.2 → 4.1 together with Django 5.0 → 5.1; two TEST steps (that pair, and django-storages with Django 5.2); Django 4.0 and 5.0, Pillow 10 and Python 3.12 flagged BREAKING |
| **Poetry:** `nsidnev/fastapi-realworld-example-app@9f1be60d9e` (February 2021) | `pyproject.toml` carets settled by `poetry.lock`: FastAPI, Uvicorn, pydantic, PyJWT, passlib, alembic, httpx, pytest, mypy, isort, black, …: 15 components | 15 deploys, 2 s: pydantic stays on 1.10 (FastAPI 0.124 supports both, and pydantic 2 is a breaking release the goal doesn't need); Python 3.8 → 3.12 (BREAKING) |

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
