---
type: Release
breaking: |-
  SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5
breaking_source: https://docs.sqlalchemy.org/en/14/changelog/migration_14.html
cycle: "1.4"
latest: 1.4.54
lts: false
name: sqlalchemy-1.4
product: sqlalchemy
registry_source: https://pypi.org/project/sqlalchemy/1.4.54/
released:
  __type: date
  value: 2021-03-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-0.4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-0.4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-0.4.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/greenlet-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/sqlalchemy-2.0.44]]"
RELEASE_OF:
  - "[[Product/sqlalchemy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    spec: greenlet 0.4.9–3.5 (!=0.4.17)
    target: "[[Product/greenlet]]"
  - evidence: requires_dist
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    spec: importlib-metadata 0–8.9.0 (any)
    target: "[[Product/importlib-metadata]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    spec: Python 3.6–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: importlib-metadata any, written when 8.x was the newest
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata any, written when 8.x was the newest
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata any, written when 8.x was the newest
    source: https://pypi.org/project/sqlalchemy/1.4.54/
    target: "[[Release/importlib-metadata-9.1.0]]"
---

SQLAlchemy 1.4, latest patch 1.4.54, released 2021-03-15. Breaking release: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5 (https://docs.sqlalchemy.org/en/14/changelog/migration_14.html).
