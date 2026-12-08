---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - gunicorn==27.0.1
  - psycopg2-binary==2.9.13
lockstep: false
major:
  - gunicorn-27.0
n: 1
name: dashboard-2022-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Gunicorn 20.1 → 27.0, psycopg2-binary 2.9.5 → 2.9.13"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 9: Gunicorn 20.1.0 does not declare Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Must happen before step 9: psycopg2-binary 2.9.5 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel). Major version: Gunicorn 20.1 → Gunicorn 27.0 crosses major versions 21, 22, 23, 24, 25, 26, 27, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Gunicorn 20.1 does not declare Python 3.12
    source: https://pypi.org/project/gunicorn/20.1.0/
    target: "[[Release/python-3.12]]"
  - reason: psycopg2-binary 2.9.5 does not support Python 3.12
    source: https://pypi.org/project/psycopg2-binary/2.9.5/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/gunicorn-20.1]]"
  - "[[Release/psycopg2-binary-2.9.5]]"
MOVES:
  - from: gunicorn-20.1
    lockstep: false
    target: "[[Release/gunicorn-27.0]]"
  - from: psycopg2-binary-2.9.5
    lockstep: false
    target: "[[Release/psycopg2-binary-2.9.13]]"
THEN:
  - "[[Step/dashboard-2022-plan-2]]"
---

Pin:
- gunicorn==27.0.1
- psycopg2-binary==2.9.13

Why now:
- Must happen before step 9: Gunicorn 20.1.0 does not declare Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Must happen before step 9: psycopg2-binary 2.9.5 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel).
- Major version: Gunicorn 20.1 → Gunicorn 27.0 crosses major versions 21, 22, 23, 24, 25, 26, 27, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Gunicorn 27.0.1 supports Python 3.10 (classifier).
- psycopg2-binary 2.9.13 supports Python 3.10 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
