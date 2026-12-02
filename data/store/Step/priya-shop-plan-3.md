---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 3
name: priya-shop-plan-3
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: Celery 5.0 → 5.5"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 9: Celery 5.0.5 does not support Python 3.10 (declares Python 3.6–3.8; evidence: classifier). Why not Celery 5.6.3: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier).
BECAUSE:
  - reason: Celery 5.6 does not support Python 3.8
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/celery-5.6]]"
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
- Why not Celery 5.6.3: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier).

Declared compatible:
- Celery 5.5.3 supports Python 3.8 (classifier).

Resolver:
- uv resolves this step's whole pin set
