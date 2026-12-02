---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - psycopg2==2.9.9
lockstep: false
major: []
n: 1
name: bakerydemo-2021-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: psycopg2 (source build) 2.7.7 → 2.9.9"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 11: psycopg2 (source build) 2.7.7 does not support Python 3.10 (declares Python 3.6–3.7; evidence: wheel). Why not psycopg2 (source build) 2.9.10: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier).
BECAUSE:
  - reason: psycopg2 (source build) 2.9.10 does not support Python 3.7
    source: https://pypi.org/project/psycopg2/2.9.10/
    target: "[[Release/psycopg2-2.9.10]]"
  - reason: psycopg2 (source build) 2.7.7 does not support Python 3.10
    source: https://pypi.org/project/psycopg2/2.7.7/
    target: "[[Release/python-3.10]]"
FROM:
  - "[[Release/psycopg2-2.7.7]]"
MOVES:
  - from: psycopg2-2.7.7
    lockstep: false
    target: "[[Release/psycopg2-2.9.9]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-2]]"
---

Pin:
- psycopg2==2.9.9

Why now:
- Must happen before step 11: psycopg2 (source build) 2.7.7 does not support Python 3.10 (declares Python 3.6–3.7; evidence: wheel).
- Why not psycopg2 (source build) 2.9.10: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.13; evidence: classifier).

Declared compatible:
- psycopg2 (source build) 2.9.9 supports Python 3.7 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
