---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - gunicorn==23.0.0
  - psycopg2==2.9.9
  - werkzeug==1.0.1
lockstep: false
major:
  - gunicorn-23.0
  - werkzeug-1.0
n: 3
name: mlh-flask-starter-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Gunicorn 21.2 → 23.0, psycopg2 (source build) 2.9.8 → 2.9.9, Werkzeug 0.16 → 1.0
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 7: Gunicorn 21.2.0 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier). Why not Gunicorn 24.0.0: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier). Must happen before step 7: psycopg2 (source build) 2.9.8 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier). Why not psycopg2 (source build) 2.9.10: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier). Must happen before step 4: Flask 2.2.5 does not support Werkzeug 0.16 (declares Werkzeug 2.2–2.3 (>=2.2.2); evidence: requires_dist). Why not Werkzeug 2.0.3: Flask 1.1.4, which the stack runs at this step, does not support it (it declares Werkzeug 0.15–1.0 (<2.0,>=0.15); evidence: requires_dist). Major version: Gunicorn 21.2 → Gunicorn 23.0 crosses major versions 22, 23, and the graph has no migration notes for it: read the changelog and test this step. Major version: Werkzeug 0.16 → Werkzeug 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Flask 2.2 does not support Werkzeug 0.16
    source: https://pypi.org/project/flask/2.2.5/
    target: "[[Release/flask-2.2]]"
  - reason: Gunicorn 24.0 does not support Python 3.7
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/gunicorn-24.0]]"
  - reason: psycopg2 (source build) 2.9.10 does not support Python 3.7
    source: https://pypi.org/project/psycopg2/2.9.10/
    target: "[[Release/psycopg2-2.9.10]]"
  - reason: Gunicorn 21.2 does not support Python 3.12
    source: https://pypi.org/project/gunicorn/21.2.0/
    target: "[[Release/python-3.12]]"
  - reason: psycopg2 (source build) 2.9.8 does not support Python 3.12
    source: https://pypi.org/project/psycopg2/2.9.8/
    target: "[[Release/python-3.12]]"
  - reason: Flask 1.1 does not support Werkzeug 2.0
    source: https://pypi.org/project/flask/1.1.4/
    target: "[[Release/werkzeug-2.0]]"
FROM:
  - "[[Release/gunicorn-21.2]]"
  - "[[Release/psycopg2-2.9.8]]"
  - "[[Release/werkzeug-0.16]]"
MOVES:
  - from: gunicorn-21.2
    lockstep: false
    target: "[[Release/gunicorn-23.0]]"
  - from: psycopg2-2.9.8
    lockstep: false
    target: "[[Release/psycopg2-2.9.9]]"
  - from: werkzeug-0.16
    lockstep: false
    target: "[[Release/werkzeug-1.0]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-4]]"
---

Pin:
- gunicorn==23.0.0
- psycopg2==2.9.9
- werkzeug==1.0.1

Why now:
- Must happen before step 7: Gunicorn 21.2.0 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier).
- Why not Gunicorn 24.0.0: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier).
- Must happen before step 7: psycopg2 (source build) 2.9.8 does not support Python 3.12 (declares Python 3.6–3.11; evidence: classifier).
- Why not psycopg2 (source build) 2.9.10: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier).
- Must happen before step 4: Flask 2.2.5 does not support Werkzeug 0.16 (declares Werkzeug 2.2–2.3 (>=2.2.2); evidence: requires_dist).
- Why not Werkzeug 2.0.3: Flask 1.1.4, which the stack runs at this step, does not support it (it declares Werkzeug 0.15–1.0 (<2.0,>=0.15); evidence: requires_dist).
- Major version: Gunicorn 21.2 → Gunicorn 23.0 crosses major versions 22, 23, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: Werkzeug 0.16 → Werkzeug 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Gunicorn 23.0.0 supports Python 3.7 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.7 (classifier).
- Werkzeug 1.0.1 supports Python 3.7 (classifier).
- Flask 1.1.4 supports Werkzeug 1.0 (requires_dist).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
