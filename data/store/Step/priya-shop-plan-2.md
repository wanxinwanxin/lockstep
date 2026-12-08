---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - celery==5.5.3
  - gunicorn==23.0.0
  - psycopg2-binary==2.9.10
lockstep: false
major:
  - gunicorn-23.0
n: 2
name: priya-shop-plan-2
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Gunicorn 20.0.4 → 23.0, Celery 5.0 → 5.5, psycopg2-binary 2.8.6 → 2.9.10
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 7: Gunicorn 20.0.4 does not declare Python 3.10 (declares Python 3.6–3.8; evidence: classifier). Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier). Must happen before step 7: Celery 5.0.5 does not declare Python 3.10 (declares Python 3.6–3.8; evidence: classifier). Why not Celery 5.6.3: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier). Must happen before step 7: psycopg2-binary 2.8.6 does not support Python 3.10 (declares Python 3.6–3.9; evidence: wheel). Why not psycopg2-binary 2.9.12: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: wheel). Major version: Gunicorn 20.0.4 → Gunicorn 23.0 crosses major versions 21, 22, 23, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Celery 5.6 does not support Python 3.8
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/celery-5.6]]"
  - reason: Gunicorn 24.0 does not support Python 3.8
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/gunicorn-24.0]]"
  - reason: psycopg2-binary 2.9.12 does not support Python 3.8
    source: https://pypi.org/project/psycopg2-binary/2.9.12/
    target: "[[Release/psycopg2-binary-2.9.12]]"
  - reason: Celery 5.0 does not declare Python 3.10
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.10]]"
  - reason: Gunicorn 20.0.4 does not declare Python 3.10
    source: https://pypi.org/project/gunicorn/20.0.4/
    target: "[[Release/python-3.10]]"
  - reason: psycopg2-binary 2.8.6 does not support Python 3.10
    source: https://pypi.org/project/psycopg2-binary/2.8.6/
    target: "[[Release/python-3.10]]"
FROM:
  - "[[Release/celery-5.0]]"
  - "[[Release/gunicorn-20.0.4]]"
  - "[[Release/psycopg2-binary-2.8.6]]"
MOVES:
  - from: celery-5.0
    lockstep: false
    target: "[[Release/celery-5.5]]"
  - from: gunicorn-20.0.4
    lockstep: false
    target: "[[Release/gunicorn-23.0]]"
  - from: psycopg2-binary-2.8.6
    lockstep: false
    target: "[[Release/psycopg2-binary-2.9.10]]"
THEN:
  - "[[Step/priya-shop-plan-3]]"
---

Pin:
- celery==5.5.3
- gunicorn==23.0.0
- psycopg2-binary==2.9.10

Why now:
- Must happen before step 7: Gunicorn 20.0.4 does not declare Python 3.10 (declares Python 3.6–3.8; evidence: classifier).
- Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier).
- Must happen before step 7: Celery 5.0.5 does not declare Python 3.10 (declares Python 3.6–3.8; evidence: classifier).
- Why not Celery 5.6.3: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier).
- Must happen before step 7: psycopg2-binary 2.8.6 does not support Python 3.10 (declares Python 3.6–3.9; evidence: wheel).
- Why not psycopg2-binary 2.9.12: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: wheel).
- Major version: Gunicorn 20.0.4 → Gunicorn 23.0 crosses major versions 21, 22, 23, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Gunicorn 23.0.0 supports Python 3.8 (classifier).
- Celery 5.5.3 supports Python 3.8 (classifier).
- psycopg2-binary 2.9.10 supports Python 3.8 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
