---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - alembic==1.12.1
  - gunicorn==23.0.0
  - psycopg2==2.9.9
  - python-dotenv==0.21.1
  - requests==2.31.0
lockstep: false
major:
  - gunicorn-23.0
n: 8
name: mlh-flask-starter-plan-8
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: alembic 1.7 → 1.12, Gunicorn 21.2 → 23.0, psycopg2 (source build) 2.9.8 → 2.9.9, python-dotenv 0.20 → 0.21, Requests 2.27 → 2.31
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 11: alembic 1.7.7 does not support Python 3.12 (declares Python 3.6–3.10; evidence: classifier). Why not alembic 1.13.3: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier). Must happen before step 11: Gunicorn 21.2.0 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier). Why not Gunicorn 24.0.0: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier). Must happen before step 11: psycopg2 (source build) 2.9.8 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier). Why not psycopg2 (source build) 2.9.10: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier). Must happen before step 11: python-dotenv 0.20.0 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier). Why not python-dotenv 1.0.1: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier). Must happen before step 11: Requests 2.27.1 does not support Python 3.12 (declares Python 3.6–3.10; evidence: classifier). Why not Requests 2.32.4: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier). Major version: Gunicorn 21.2 → Gunicorn 23.0 crosses major versions 22, 23, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: alembic 1.13 does not support Python 3.7
    source: https://pypi.org/project/alembic/1.13.3/
    target: "[[Release/alembic-1.13]]"
  - reason: Gunicorn 24.0 does not support Python 3.7
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/gunicorn-24.0]]"
  - reason: psycopg2 (source build) 2.9.10 does not support Python 3.7
    source: https://pypi.org/project/psycopg2/2.9.10/
    target: "[[Release/psycopg2-2.9.10]]"
  - reason: Gunicorn 21.2 does not support Python 3.12
    source: https://pypi.org/project/gunicorn/21.2.0/
    target: "[[Release/python-3.12]]"
  - reason: Requests 2.27 does not support Python 3.12
    source: https://pypi.org/project/requests/2.27.1/
    target: "[[Release/python-3.12]]"
  - reason: alembic 1.7 does not support Python 3.12
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/python-3.12]]"
  - reason: psycopg2 (source build) 2.9.8 does not support Python 3.12
    source: https://pypi.org/project/psycopg2/2.9.8/
    target: "[[Release/python-3.12]]"
  - reason: python-dotenv 0.20 does not support Python 3.12
    source: https://pypi.org/project/python-dotenv/0.20.0/
    target: "[[Release/python-3.12]]"
  - reason: python-dotenv 1.0 does not support Python 3.7
    source: https://pypi.org/project/python-dotenv/1.0.1/
    target: "[[Release/python-dotenv-1.0]]"
  - reason: Requests 2.32.4 does not support Python 3.7
    source: https://pypi.org/project/requests/2.32.4/
    target: "[[Release/requests-2.32.4]]"
FROM:
  - "[[Release/alembic-1.7]]"
  - "[[Release/gunicorn-21.2]]"
  - "[[Release/psycopg2-2.9.8]]"
  - "[[Release/python-dotenv-0.20]]"
  - "[[Release/requests-2.27]]"
MOVES:
  - from: alembic-1.7
    lockstep: false
    target: "[[Release/alembic-1.12]]"
  - from: gunicorn-21.2
    lockstep: false
    target: "[[Release/gunicorn-23.0]]"
  - from: psycopg2-2.9.8
    lockstep: false
    target: "[[Release/psycopg2-2.9.9]]"
  - from: python-dotenv-0.20
    lockstep: false
    target: "[[Release/python-dotenv-0.21]]"
  - from: requests-2.27
    lockstep: false
    target: "[[Release/requests-2.31]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-9]]"
---

Pin:
- alembic==1.12.1
- gunicorn==23.0.0
- psycopg2==2.9.9
- python-dotenv==0.21.1
- requests==2.31.0

Why now:
- Must happen before step 11: alembic 1.7.7 does not support Python 3.12 (declares Python 3.6–3.10; evidence: classifier).
- Why not alembic 1.13.3: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier).
- Must happen before step 11: Gunicorn 21.2.0 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier).
- Why not Gunicorn 24.0.0: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier).
- Must happen before step 11: psycopg2 (source build) 2.9.8 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier).
- Why not psycopg2 (source build) 2.9.10: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier).
- Must happen before step 11: python-dotenv 0.20.0 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier).
- Why not python-dotenv 1.0.1: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier).
- Must happen before step 11: Requests 2.27.1 does not support Python 3.12 (declares Python 3.6–3.10; evidence: classifier).
- Why not Requests 2.32.4: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier).
- Major version: Gunicorn 21.2 → Gunicorn 23.0 crosses major versions 22, 23, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- alembic 1.12.1 supports Python 3.7 (classifier).
- alembic 1.12.1 supports SQLAlchemy 1.4 (requires_dist).
- Gunicorn 23.0.0 supports Python 3.7 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.7 (classifier).
- python-dotenv 0.21.1 supports Python 3.7 (classifier).
- Requests 2.31.0 supports certifi 2025.4.26 (requires_dist).
- Requests 2.31.0 supports idna 3.10 (requires_dist).
- Requests 2.31.0 supports Python 3.7 (classifier).
- Requests 2.31.0 supports urllib3 1.26.20 (requires_dist).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
