---
type: Release
cycle: "1.4"
latest: 1.4.3
lts: false
name: alembic-1.4
needs:
  - python-editor>=0.3
product: alembic
registry_source: https://pypi.org/project/alembic/1.4.3/
released:
  __type: date
  value: 2020-02-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/sqlalchemy-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/sqlalchemy-1.3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/sqlalchemy-1.3.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/sqlalchemy-1.4]]"
NEXT:
  - "[[Release/alembic-1.5]]"
RELEASE_OF:
  - "[[Product/alembic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.4.3/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    spec: python-dateutil 2.6–2.9 (any)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.4.3/
    spec: SQLAlchemy 1.2–1.4 (>=1.1.0)
    target: "[[Product/sqlalchemy]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-3.9]]"
  - declared: python-dateutil any, written when 2.x was the newest
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil any, written when 2.x was the newest
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/python-dateutil-4.0]]"
  - declared: SQLAlchemy >=1.1.0, written when 1.x was the newest
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - declared: SQLAlchemy >=1.1.0, written when 1.x was the newest
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/sqlalchemy-2.0.58]]"
  - declared: SQLAlchemy >=1.1.0, written when 1.x was the newest
    source: https://pypi.org/project/alembic/1.4.3/
    target: "[[Release/sqlalchemy-2.1]]"
---

alembic 1.4, latest patch 1.4.3, released 2020-02-04.
