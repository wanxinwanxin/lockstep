---
type: Release
cycle: "1.10"
latest: 1.10.4
lts: false
name: alembic-1.10
needs:
  - importlib-resources; python_version < "3.9"
product: alembic
registry_source: https://pypi.org/project/alembic/1.10.4/
released:
  __type: date
  value: 2023-03-05
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/sqlalchemy-1.3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/sqlalchemy-1.3.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/sqlalchemy-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/sqlalchemy-2.0.58]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/sqlalchemy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/alembic-1.11]]"
RELEASE_OF:
  - "[[Product/alembic]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    spec: importlib-metadata 0–6.11.0 (any)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/alembic/1.10.4/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    spec: SQLAlchemy 1.3.15–2.1 (>=1.3.0)
    target: "[[Product/sqlalchemy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/alembic/1.10.4/
    spec: typing-extensions 4.0–4.16 (>=4)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: importlib-metadata any, written when 6.x was the newest
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata any, written when 6.x was the newest
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata any, written when 6.x was the newest
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata any, written when 6.x was the newest
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata any, written when 6.x was the newest
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata any, written when 6.x was the newest
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata any, written when 6.x was the newest
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/alembic/1.10.4/
    target: "[[Release/python-3.15]]"
---

alembic 1.10, latest patch 1.10.4, released 2023-03-05.
