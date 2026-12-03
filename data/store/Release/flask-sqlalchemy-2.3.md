---
type: Release
cycle: "2.3"
latest: 2.3.2
lts: false
name: flask-sqlalchemy-2.3
product: flask-sqlalchemy
registry_source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
released:
  __type: date
  value: 2017-09-28
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-0.12]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/sqlalchemy-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/sqlalchemy-1.3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/sqlalchemy-1.3.24]]"
NEXT:
  - "[[Release/flask-sqlalchemy-2.4]]"
RELEASE_OF:
  - "[[Product/flask-sqlalchemy]]"
REQUIRES:
  - evidence: wheel
    source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-3-0-0
    spec: Flask 0.10–0.12 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-SQLAlchemy 3.0.0 is the first release for Flask 3.0)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: wheel
    source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-2-5-0
    spec: SQLAlchemy 1.2–1.3.24 (SQLAlchemy 1.4 made URL objects immutable, and Flask-SQLAlchemy before 2.5 assigns to them; Flask-SQLAlchemy 2.5.0 is the first release for SQLAlchemy 1.4)
    target: "[[Product/sqlalchemy]]"
UNDECLARED:
  - declared: Flask >=0.10, written when 0.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-1.0]]"
  - declared: Flask >=0.10, written when 0.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-1.1]]"
  - declared: Flask >=0.10, written when 0.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-2.0]]"
  - declared: Flask >=0.10, written when 0.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-2.1]]"
  - declared: Flask >=0.10, written when 0.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-2.2]]"
  - declared: Flask >=0.10, written when 0.x was the newest
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/flask-2.3]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-sqlalchemy/2.3.2/
    target: "[[Release/python-3.9]]"
---

Flask-SQLAlchemy 2.3, latest patch 2.3.2, released 2017-09-28.
