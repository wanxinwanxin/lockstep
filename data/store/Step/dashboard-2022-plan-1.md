---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 1
name: dashboard-2022-plan-1
status: todo
summary: "Upgrade: Gunicorn 20.1 → 27.0"
track: server
untested: false
unverified: false
why: |-
  Must happen before step 10: Gunicorn 20.1.0 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
BECAUSE:
  - reason: Gunicorn 20.1 does not support Python 3.12
    source: https://pypi.org/project/gunicorn/20.1.0/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/gunicorn-20.1]]"
MOVES:
  - from: gunicorn-20.1
    lockstep: false
    target: "[[Release/gunicorn-27.0]]"
THEN:
  - "[[Step/dashboard-2022-plan-2]]"
---

Why now:
- Must happen before step 10: Gunicorn 20.1.0 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier).

Declared compatible:
- Gunicorn 27.0.1 supports Python 3.10 (classifier).
