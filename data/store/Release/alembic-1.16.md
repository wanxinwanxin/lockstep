---
type: Release
cycle: "1.16"
latest: 1.16.5
lts: false
name: alembic-1.16
needs:
  - tomli; python_version < "3.11"
product: alembic
registry_source: https://pypi.org/project/alembic/1.16.5/
released:
  __type: date
  value: 2025-05-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/sqlalchemy-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/sqlalchemy-2.0.58]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/sqlalchemy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/alembic-1.17]]"
RELEASE_OF:
  - "[[Product/alembic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.16.5/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    spec: SQLAlchemy 1.4–2.1 (>=1.4.0)
    target: "[[Product/sqlalchemy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.16.5/
    spec: typing-extensions 4.12–4.16 (>=4.12)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/alembic/1.16.5/
    target: "[[Release/python-3.15]]"
---

alembic 1.16, latest patch 1.16.5, released 2025-05-21.
