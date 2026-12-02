---
type: Release
cycle: "1.17"
latest: 1.17.2
lts: false
name: alembic-1.17
needs:
  - tomli; python_version < "3.11"
product: alembic
registry_source: https://pypi.org/project/alembic/1.17.2/
released:
  __type: date
  value: 2025-10-11
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/python-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/sqlalchemy-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/sqlalchemy-2.0.58]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/sqlalchemy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/alembic-1.18]]"
RELEASE_OF:
  - "[[Product/alembic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.17.2/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    spec: SQLAlchemy 1.4–2.1 (>=1.4.0)
    target: "[[Product/sqlalchemy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.17.2/
    spec: typing-extensions 4.12–4.16 (>=4.12)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/alembic/1.17.2/
    target: "[[Release/python-3.15]]"
---

alembic 1.17, latest patch 1.17.2, released 2025-10-11.
