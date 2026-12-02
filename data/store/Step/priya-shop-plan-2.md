---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major:
  - gunicorn-23.0
n: 2
name: priya-shop-plan-2
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: Gunicorn 20.0.4 → 23.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 9: Gunicorn 20.0.4 does not support Python 3.10 (declares Python 3.6–3.8; evidence: classifier). Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier). Major version: Gunicorn 20.0.4 → Gunicorn 23.0 crosses major versions 21, 22, 23, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Gunicorn 24.0 does not support Python 3.8
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/gunicorn-24.0]]"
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
- Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier).
- Major version: Gunicorn 20.0.4 → Gunicorn 23.0 crosses major versions 21, 22, 23, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Gunicorn 23.0.0 supports Python 3.8 (classifier).

Resolver:
- uv resolves this step's whole pin set
