---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - idna==3.10
  - sqlalchemy==1.4.54
  - urllib3==1.26.20
lockstep: false
major:
  - idna-3.10
n: 4
name: mlh-flask-starter-plan-4
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: idna 2.8 → 3.10, SQLAlchemy 1.3.24 → 1.4, urllib3 1.24 → 1.26.20"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 5: idna 2.8 does not declare Python 3.7 (declares Python 3.6; evidence: classifier). Why not idna 3.11: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.14; evidence: classifier). Must happen before step 7: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.24 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist). Why not SQLAlchemy 2.0.44: alembic 1.7.7, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.3.15–1.4 (>=1.3.0); evidence: requires_dist). Must happen before step 5: urllib3 1.24.3 does not declare Python 3.7 (declares Python 3.6 (Python 3.12 broke the six.moves importer that urllib3 before 1.26.5 vendors (six 1.12); requests before 2.25 caps urllib3 below 1.26; urllib3 1.26.5 is the first release for Python 3.12); evidence: wheel). Why not urllib3 2.0.7: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier). Major version: idna 2.8 → idna 3.10 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Flask-SQLAlchemy 3.0 does not support SQLAlchemy 1.3.24
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: idna 3.11 does not support Python 3.6
    source: https://pypi.org/project/idna/3.11/
    target: "[[Release/idna-3.11]]"
  - reason: idna 2.8 does not declare Python 3.7
    source: https://pypi.org/project/idna/2.8/
    target: "[[Release/python-3.7]]"
  - reason: urllib3 1.24 does not declare Python 3.7
    source: https://github.com/urllib3/urllib3/blob/main/CHANGES.rst#1265-2021-05-26
    target: "[[Release/python-3.7]]"
  - reason: alembic 1.7 does not support SQLAlchemy 2.0.44
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - reason: urllib3 2.0 does not support Python 3.6
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/urllib3-2.0]]"
FROM:
  - "[[Release/idna-2.8]]"
  - "[[Release/sqlalchemy-1.3.24]]"
  - "[[Release/urllib3-1.24]]"
MOVES:
  - from: idna-2.8
    lockstep: false
    target: "[[Release/idna-3.10]]"
  - from: sqlalchemy-1.3.24
    lockstep: false
    target: "[[Release/sqlalchemy-1.4]]"
  - from: urllib3-1.24
    lockstep: false
    target: "[[Release/urllib3-1.26.20]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-5]]"
---

Pin:
- idna==3.10
- sqlalchemy==1.4.54
- urllib3==1.26.20

Why now:
- Must happen before step 5: idna 2.8 does not declare Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not idna 3.11: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.14; evidence: classifier).
- Must happen before step 7: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.24 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist).
- Why not SQLAlchemy 2.0.44: alembic 1.7.7, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.3.15–1.4 (>=1.3.0); evidence: requires_dist).
- Must happen before step 5: urllib3 1.24.3 does not declare Python 3.7 (declares Python 3.6 (Python 3.12 broke the six.moves importer that urllib3 before 1.26.5 vendors (six 1.12); requests before 2.25 caps urllib3 below 1.26; urllib3 1.26.5 is the first release for Python 3.12); evidence: wheel).
- Why not urllib3 2.0.7: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier).
- Major version: idna 2.8 → idna 3.10 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- idna 3.10 supports Python 3.6 (classifier).
- Requests 2.27.1 supports idna 3.10 (requires_dist).
- SQLAlchemy 1.4.54 supports Python 3.6 (wheel).
- alembic 1.7.7 supports SQLAlchemy 1.4 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports SQLAlchemy 1.4 (requires_dist).
- urllib3 1.26.20 supports Python 3.6 (classifier).
- Requests 2.27.1 supports urllib3 1.26.20 (requires_dist).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
