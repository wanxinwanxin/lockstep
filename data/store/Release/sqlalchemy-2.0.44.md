---
type: Release
breaking: SQLAlchemy 2.0 removed the 1.x usage styles (implicit execution, string queries without text()); 1.4 warns about them first
breaking_source: https://docs.sqlalchemy.org/en/20/changelog/migration_20.html
cycle: 2.0.44
latest: 2.0.44
lts: false
name: sqlalchemy-2.0.44
product: sqlalchemy
registry_source: https://pypi.org/project/sqlalchemy/2.0.44/
released:
  __type: date
  value: 2023-01-26
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/sqlalchemy-2.0.58]]"
RELEASE_OF:
  - "[[Product/sqlalchemy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/sqlalchemy/2.0.44/
    spec: Python 3.7–3.13
    target: "[[Product/python]]"
---

SQLAlchemy 2.0.44, latest patch 2.0.44, released 2023-01-26. Breaking release: SQLAlchemy 2.0 removed the 1.x usage styles (implicit execution, string queries without text()); 1.4 warns about them first (https://docs.sqlalchemy.org/en/20/changelog/migration_20.html).
