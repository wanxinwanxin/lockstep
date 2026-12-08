---
type: Release
breaking: Flask-SQLAlchemy 3.0 removed the code deprecated in 2.x, needs an active app context to use the session or engine, no longer defaults SQLALCHEMY_DATABASE_URI to an in-memory SQLite database, and renames bind to bind_key
breaking_source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-3-0-0
cycle: "3.0"
latest: 3.0.5
lts: false
name: flask-sqlalchemy-3.0
product: flask-sqlalchemy
registry_source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
released:
  __type: date
  value: 2022-10-04
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/sqlalchemy-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/sqlalchemy-2.0.58]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/sqlalchemy-2.1]]"
NEXT:
  - "[[Release/flask-sqlalchemy-3.1]]"
RELEASE_OF:
  - "[[Product/flask-sqlalchemy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    spec: Flask 2.2–2.3 (>=2.2.5)
    target: "[[Product/flask]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    spec: SQLAlchemy 1.4–2.1 (>=1.4.18)
    target: "[[Product/sqlalchemy]]"
UNDECLARED:
  - declared: Flask >=2.2.5, written when 2.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=2.2.5, written when 2.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-3.1]]"
---

Flask-SQLAlchemy 3.0, latest patch 3.0.5, released 2022-10-04. Breaking release: Flask-SQLAlchemy 3.0 removed the code deprecated in 2.x, needs an active app context to use the session or engine, no longer defaults SQLALCHEMY_DATABASE_URI to an in-memory SQLite database, and renames bind to bind_key (https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-3-0-0).
