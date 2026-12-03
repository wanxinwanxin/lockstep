---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - requests==2.27.1
  - six==1.17.0
  - sqlalchemy==1.4.54
  - werkzeug==0.16.1
lockstep: false
major: []
n: 3
name: mlh-flask-starter-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Requests 2.21 → 2.27, six 1.12 → 1.17, SQLAlchemy 1.3.15 → 1.4, Werkzeug 0.14 → 0.16
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 4: Requests 2.21.0 does not support idna 3.10 (declares idna 2.6–2.8 (<2.9,>=2.5); evidence: requires_dist). Why not Requests 2.28.2: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier). Must happen before step 11: six 1.12.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog). Must happen before step 7: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist). Why not SQLAlchemy 2.0.44: alembic 1.7.7, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.3.15–1.4 (>=1.3.0); evidence: requires_dist). Must happen before step 5: Werkzeug 0.14.1 does not declare Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Werkzeug 0.15.0 is the first release for Python 3.10); evidence: changelog). Why not Werkzeug 1.0.1: Flask 1.0.4, which the stack runs at this step, does not support it (it declares Werkzeug 0.14–0.16 (>=0.14); evidence: requires_dist).
BECAUSE:
  - reason: Flask-SQLAlchemy 3.0 does not support SQLAlchemy 1.3.15
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: Requests 2.21 does not support idna 3.10
    source: https://pypi.org/project/requests/2.21.0/
    target: "[[Release/idna-3.10]]"
  - reason: six 1.12 does not support Python 3.12
    source: https://github.com/benjaminp/six/blob/main/CHANGES
    target: "[[Release/python-3.12]]"
  - reason: Werkzeug 0.14 does not declare Python 3.7
    source: https://pypi.org/project/Werkzeug/0.15.0/
    target: "[[Release/python-3.7]]"
  - reason: Requests 2.28 does not support Python 3.6
    source: https://pypi.org/project/requests/2.28.2/
    target: "[[Release/requests-2.28]]"
  - reason: alembic 1.7 does not support SQLAlchemy 2.0.44
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - reason: Flask 1.0 does not support Werkzeug 1.0
    source: https://pypi.org/project/flask/1.0.4/
    target: "[[Release/werkzeug-1.0]]"
FROM:
  - "[[Release/requests-2.21]]"
  - "[[Release/six-1.12]]"
  - "[[Release/sqlalchemy-1.3.15]]"
  - "[[Release/werkzeug-0.14]]"
MOVES:
  - from: requests-2.21
    lockstep: false
    target: "[[Release/requests-2.27]]"
  - from: six-1.12
    lockstep: false
    target: "[[Release/six-1.17]]"
  - from: sqlalchemy-1.3.15
    lockstep: false
    target: "[[Release/sqlalchemy-1.4]]"
  - from: werkzeug-0.14
    lockstep: false
    target: "[[Release/werkzeug-0.16]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-4]]"
---

Pin:
- requests==2.27.1
- six==1.17.0
- sqlalchemy==1.4.54
- werkzeug==0.16.1

Why now:
- Must happen before step 4: Requests 2.21.0 does not support idna 3.10 (declares idna 2.6–2.8 (<2.9,>=2.5); evidence: requires_dist).
- Why not Requests 2.28.2: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier).
- Must happen before step 11: six 1.12.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog).
- Must happen before step 7: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist).
- Why not SQLAlchemy 2.0.44: alembic 1.7.7, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.3.15–1.4 (>=1.3.0); evidence: requires_dist).
- Must happen before step 5: Werkzeug 0.14.1 does not declare Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Werkzeug 0.15.0 is the first release for Python 3.10); evidence: changelog).
- Why not Werkzeug 1.0.1: Flask 1.0.4, which the stack runs at this step, does not support it (it declares Werkzeug 0.14–0.16 (>=0.14); evidence: requires_dist).

Declared compatible:
- Requests 2.27.1 supports certifi 2025.4.26 (requires_dist).
- Requests 2.27.1 supports idna 2.8 (requires_dist).
- Requests 2.27.1 supports Python 3.6 (classifier).
- Requests 2.27.1 supports urllib3 1.24 (requires_dist).
- six 1.17.0 supports Python 3.6 (requires_python).
- SQLAlchemy 1.4.54 supports Python 3.6 (wheel).
- alembic 1.7.7 supports SQLAlchemy 1.4 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports SQLAlchemy 1.4 (requires_dist).
- Werkzeug 0.16.1 supports Python 3.6 (classifier).
- Flask 1.0.4 supports Werkzeug 0.16 (requires_dist).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
