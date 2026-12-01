---
type: Step
action: upgrade
lockstep: false
n: 3
name: priya-shop-plan-3
status: todo
summary: "Upgrade: Celery 5.0 → 5.5"
track: server
untested: false
why: |-
  Must happen before step 9: Celery 5.0.5 does not support Python 3.10 (declares Python 3.6–3.8; evidence: classifier).
BECAUSE:
  - reason: Celery 5.0 does not support Python 3.10
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.10]]"
FROM:
  - "[[Release/celery-5.0]]"
MOVES:
  - from: celery-5.0
    lockstep: false
    target: "[[Release/celery-5.5]]"
THEN:
  - "[[Step/priya-shop-plan-4]]"
---

Why now:
- Must happen before step 9: Celery 5.0.5 does not support Python 3.10 (declares Python 3.6–3.8; evidence: classifier).

Safe because:
- Celery 5.5.3 supports Python 3.8 (classifier).
