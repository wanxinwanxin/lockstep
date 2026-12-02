---
type: Release
cycle: "1.7"
latest: 1.7.7
lts: false
name: alembic-1.7
needs:
  - importlib-resources; python_version < "3.9"
product: alembic
registry_source: https://pypi.org/project/alembic/1.7.7/
released:
  __type: date
  value: 2021-08-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-1.3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-1.3.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-1.4]]"
NEXT:
  - "[[Release/alembic-1.8]]"
RELEASE_OF:
  - "[[Product/alembic]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    spec: importlib-metadata 0–4.13.0 (any)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.7.7/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.7.7/
    spec: SQLAlchemy 1.3.15–1.4 (>=1.3.0)
    target: "[[Product/sqlalchemy]]"
UNDECLARED:
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.15]]"
  - declared: SQLAlchemy >=1.3.0, written when 1.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - declared: SQLAlchemy >=1.3.0, written when 1.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-2.0.58]]"
  - declared: SQLAlchemy >=1.3.0, written when 1.x was the newest
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-2.1]]"
---

alembic 1.7, latest patch 1.7.7, released 2021-08-30.
