---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - gunicorn==23.0.0
lockstep: false
major:
  - gunicorn-23.0
n: 1
name: django-on-docker-2020-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Gunicorn 20.0.4 → 23.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 8: Gunicorn 20.0.4 does not support Python 3.12 (declares Python 3.6–3.8; evidence: classifier). Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier). Major version: Gunicorn 20.0.4 → Gunicorn 23.0 crosses major versions 21, 22, 23, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Gunicorn 24.0 does not support Python 3.8
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/gunicorn-24.0]]"
  - reason: Gunicorn 20.0.4 does not support Python 3.12
    source: https://pypi.org/project/gunicorn/20.0.4/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/gunicorn-20.0.4]]"
MOVES:
  - from: gunicorn-20.0.4
    lockstep: false
    target: "[[Release/gunicorn-23.0]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-2]]"
---

Pin:
- gunicorn==23.0.0

Why now:
- Must happen before step 8: Gunicorn 20.0.4 does not support Python 3.12 (declares Python 3.6–3.8; evidence: classifier).
- Why not Gunicorn 24.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.10–3.13; evidence: classifier).
- Major version: Gunicorn 20.0.4 → Gunicorn 23.0 crosses major versions 21, 22, 23, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Gunicorn 23.0.0 supports Python 3.8 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
