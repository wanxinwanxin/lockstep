---
type: Step
action: upgrade
lockstep: false
n: 2
name: priya-shop-plan-2
status: todo
summary: "Upgrade: Gunicorn 20.0.4 → 23.0"
track: server
untested: false
why: |-
  Must happen before step 9: Gunicorn 20.0.4 does not support Python 3.10 (declares Python 3.6–3.8; evidence: classifier).
BECAUSE:
  - reason: Gunicorn 20.0.4 does not support Python 3.10
    source: https://pypi.org/project/gunicorn/20.0.4/
    target: "[[Release/python-3.10]]"
FROM:
  - "[[Release/gunicorn-20.0.4]]"
MOVES:
  - from: gunicorn-20.0.4
    lockstep: false
    target: "[[Release/gunicorn-23.0]]"
THEN:
  - "[[Step/priya-shop-plan-3]]"
---

Why now:
- Must happen before step 9: Gunicorn 20.0.4 does not support Python 3.10 (declares Python 3.6–3.8; evidence: classifier).

Safe because:
- Gunicorn 23.0.0 supports Python 3.8 (classifier).
