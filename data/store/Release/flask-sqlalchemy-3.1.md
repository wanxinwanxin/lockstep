---
type: Release
cycle: "3.1"
latest: 3.1.1
lts: false
name: flask-sqlalchemy-3.1
product: flask-sqlalchemy
registry_source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
released:
  __type: date
  value: 2023-09-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/sqlalchemy-2.0.58]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/sqlalchemy-2.1]]"
RELEASE_OF:
  - "[[Product/flask-sqlalchemy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    spec: Flask 2.2–2.3 (>=2.2.5)
    target: "[[Product/flask]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    spec: SQLAlchemy 2.0.44–2.1 (>=2.0.16)
    target: "[[Product/sqlalchemy]]"
UNDECLARED:
  - declared: Flask >=2.2.5, written when 2.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=2.2.5, written when 2.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/flask-3.1]]"
---

Flask-SQLAlchemy 3.1, latest patch 3.1.1, released 2023-09-11.
