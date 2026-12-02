---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - psycopg2-binary==2.9.10
lockstep: false
major: []
n: 3
name: django-on-docker-2020-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: psycopg2-binary 2.8.6 → 2.9.10"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 8: psycopg2-binary 2.8.6 does not support Python 3.12 (declares Python 3.6–3.9; evidence: wheel). Why not psycopg2-binary 2.9.12: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: wheel).
BECAUSE:
  - reason: psycopg2-binary 2.9.12 does not support Python 3.8
    source: https://pypi.org/project/psycopg2-binary/2.9.12/
    target: "[[Release/psycopg2-binary-2.9.12]]"
  - reason: psycopg2-binary 2.8.6 does not support Python 3.12
    source: https://pypi.org/project/psycopg2-binary/2.8.6/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/psycopg2-binary-2.8.6]]"
MOVES:
  - from: psycopg2-binary-2.8.6
    lockstep: false
    target: "[[Release/psycopg2-binary-2.9.10]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-4]]"
---

Pin:
- psycopg2-binary==2.9.10

Why now:
- Must happen before step 8: psycopg2-binary 2.8.6 does not support Python 3.12 (declares Python 3.6–3.9; evidence: wheel).
- Why not psycopg2-binary 2.9.12: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: wheel).

Declared compatible:
- psycopg2-binary 2.9.10 supports Python 3.8 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
