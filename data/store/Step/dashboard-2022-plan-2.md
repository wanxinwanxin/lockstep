---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 2
name: dashboard-2022-plan-2
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: psycopg2-binary 2.9.5 → 2.9.13"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 10: psycopg2-binary 2.9.5 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel).
BECAUSE:
  - reason: psycopg2-binary 2.9.5 does not support Python 3.12
    source: https://pypi.org/project/psycopg2-binary/2.9.5/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/psycopg2-binary-2.9.5]]"
MOVES:
  - from: psycopg2-binary-2.9.5
    lockstep: false
    target: "[[Release/psycopg2-binary-2.9.13]]"
THEN:
  - "[[Step/dashboard-2022-plan-3]]"
---

Why now:
- Must happen before step 10: psycopg2-binary 2.9.5 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel).

Declared compatible:
- psycopg2-binary 2.9.13 supports Python 3.10 (wheel).

Resolver:
- uv resolves this step's whole pin set
