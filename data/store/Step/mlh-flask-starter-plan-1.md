---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - alembic==1.7.7
  - certifi==2025.4.26
  - cffi==1.15.1
  - click==7.1.2
  - flask-sqlalchemy==2.5.1
lockstep: false
major: []
n: 1
name: mlh-flask-starter-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: alembic 1.0 → 1.7, certifi 2018 → 2025.4.26, cffi 1.11 → 1.15, click 7.0 → 7.1, Flask-SQLAlchemy 2.3 → 2.5
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 5: alembic 1.0.11 does not declare Python 3.7 (declares Python 3.6; evidence: classifier). Why not alembic 1.8.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.10; evidence: classifier). Must happen before step 9: certifi 2018.11.29 does not declare Python 3.8 (declares Python 3.6–3.7; evidence: classifier). Why not certifi 2025.11.12: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.14; evidence: classifier). Must happen before step 9: cffi 1.11.5 does not support Python 3.8 (declares Python 3.6–3.7; evidence: wheel). Why not cffi 1.16.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: wheel). Must happen before step 7: Flask 2.2.5 does not support click 7.0 (declares click 8.0–8.5 (>=8.0); evidence: requires_dist). Why not click 8.0.4: Flask 1.0.4, which the stack runs at this step, does not support it (it declares click 6.7–7.1 (>=5.1); evidence: requires_dist). Must happen before step 4: Flask-SQLAlchemy 2.3.2 does not support SQLAlchemy 1.4 (declares SQLAlchemy 1.2–1.3.24 (SQLAlchemy 1.4 made URL objects immutable, and Flask-SQLAlchemy before 2.5 assigns to them; Flask-SQLAlchemy 2.5.0 is the first release for SQLAlchemy 1.4); evidence: wheel). Why not Flask-SQLAlchemy 3.0.5: it does not support Flask 1.0, which the stack runs at this step (it declares Flask 2.2–2.3 (>=2.2.5); evidence: requires_dist).
BECAUSE:
  - reason: alembic 1.8 does not support Python 3.6
    source: https://pypi.org/project/alembic/1.8.1/
    target: "[[Release/alembic-1.8]]"
  - reason: certifi 2025.11.12 does not support Python 3.6
    source: https://pypi.org/project/certifi/2025.11.12/
    target: "[[Release/certifi-2025.11.12]]"
  - reason: cffi 1.16 does not support Python 3.6
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/cffi-1.16]]"
  - reason: Flask 1.0 does not support click 8.0
    source: https://pypi.org/project/flask/1.0.4/
    target: "[[Release/click-8.0]]"
  - reason: Flask 2.2 does not support click 7.0
    source: https://pypi.org/project/flask/2.2.5/
    target: "[[Release/flask-2.2]]"
  - reason: Flask-SQLAlchemy 3.0 does not support Flask 1.0
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: alembic 1.0 does not declare Python 3.7
    source: https://pypi.org/project/alembic/1.0.11/
    target: "[[Release/python-3.7]]"
  - reason: certifi 2018 does not declare Python 3.8
    source: https://pypi.org/project/certifi/2018.11.29/
    target: "[[Release/python-3.8]]"
  - reason: cffi 1.11 does not support Python 3.8
    source: https://pypi.org/project/cffi/1.11.5/
    target: "[[Release/python-3.8]]"
  - reason: Flask-SQLAlchemy 2.3 does not support SQLAlchemy 1.4
    source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-2-5-0
    target: "[[Release/sqlalchemy-1.4]]"
FROM:
  - "[[Release/alembic-1.0]]"
  - "[[Release/certifi-2018]]"
  - "[[Release/cffi-1.11]]"
  - "[[Release/click-7.0]]"
  - "[[Release/flask-sqlalchemy-2.3]]"
MOVES:
  - from: alembic-1.0
    lockstep: false
    target: "[[Release/alembic-1.7]]"
  - from: certifi-2018
    lockstep: false
    target: "[[Release/certifi-2025.4.26]]"
  - from: cffi-1.11
    lockstep: false
    target: "[[Release/cffi-1.15]]"
  - from: click-7.0
    lockstep: false
    target: "[[Release/click-7.1]]"
  - from: flask-sqlalchemy-2.3
    lockstep: false
    target: "[[Release/flask-sqlalchemy-2.5]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-2]]"
---

Pin:
- alembic==1.7.7
- certifi==2025.4.26
- cffi==1.15.1
- click==7.1.2
- flask-sqlalchemy==2.5.1

Why now:
- Must happen before step 5: alembic 1.0.11 does not declare Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not alembic 1.8.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.10; evidence: classifier).
- Must happen before step 9: certifi 2018.11.29 does not declare Python 3.8 (declares Python 3.6–3.7; evidence: classifier).
- Why not certifi 2025.11.12: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.14; evidence: classifier).
- Must happen before step 9: cffi 1.11.5 does not support Python 3.8 (declares Python 3.6–3.7; evidence: wheel).
- Why not cffi 1.16.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: wheel).
- Must happen before step 7: Flask 2.2.5 does not support click 7.0 (declares click 8.0–8.5 (>=8.0); evidence: requires_dist).
- Why not click 8.0.4: Flask 1.0.4, which the stack runs at this step, does not support it (it declares click 6.7–7.1 (>=5.1); evidence: requires_dist).
- Must happen before step 4: Flask-SQLAlchemy 2.3.2 does not support SQLAlchemy 1.4 (declares SQLAlchemy 1.2–1.3.24 (SQLAlchemy 1.4 made URL objects immutable, and Flask-SQLAlchemy before 2.5 assigns to them; Flask-SQLAlchemy 2.5.0 is the first release for SQLAlchemy 1.4); evidence: wheel).
- Why not Flask-SQLAlchemy 3.0.5: it does not support Flask 1.0, which the stack runs at this step (it declares Flask 2.2–2.3 (>=2.2.5); evidence: requires_dist).

Declared compatible:
- alembic 1.7.7 supports Python 3.6 (classifier).
- alembic 1.7.7 supports SQLAlchemy 1.3.15 (requires_dist).
- certifi 2025.4.26 supports Python 3.6 (classifier).
- Requests 2.21.0 supports certifi 2025.4.26 (requires_dist).
- cffi 1.15.1 supports pycparser 2.19 (requires_dist).
- cffi 1.15.1 supports Python 3.6 (wheel).
- click 7.1.2 supports Python 3.6 (requires_python).
- Flask 1.0.4 supports click 7.1 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports Flask 1.0 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports Python 3.6 (classifier).
- Flask-SQLAlchemy 2.5.1 supports SQLAlchemy 1.3.15 (requires_dist).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
