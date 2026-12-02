---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django-storages==1.12.3
  - whitenoise==6.0.0
lockstep: false
major:
  - whitenoise-6.0
n: 4
name: bakerydemo-2021-plan-4
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: django-storages 1.8 → 1.12, WhiteNoise 5.0 → 6.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Why not django-storages 1.13.2: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0, 4.1; evidence: classifier). Why not WhiteNoise 6.1.0: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0; evidence: classifier). Major version: WhiteNoise 5.0 → WhiteNoise 6.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: django-storages 1.13 does not support Django 3.1
    source: https://pypi.org/project/django-storages/1.13.2/
    target: "[[Release/django-storages-1.13]]"
  - reason: WhiteNoise 6.1 does not support Django 3.1
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/whitenoise-6.1]]"
FROM:
  - "[[Release/django-storages-1.8]]"
  - "[[Release/whitenoise-5.0]]"
MOVES:
  - from: django-storages-1.8
    lockstep: false
    target: "[[Release/django-storages-1.12]]"
  - from: whitenoise-5.0
    lockstep: false
    target: "[[Release/whitenoise-6.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-5]]"
---

Pin:
- django-storages==1.12.3
- whitenoise==6.0.0

Why now:
- Why not django-storages 1.13.2: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0, 4.1; evidence: classifier).
- Why not WhiteNoise 6.1.0: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0; evidence: classifier).
- Major version: WhiteNoise 5.0 → WhiteNoise 6.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- django-storages 1.12.3 supports Django 3.1 (classifier).
- django-storages 1.12.3 supports Python 3.7 (classifier).
- WhiteNoise 6.0.0 supports Django 3.1 (classifier).
- WhiteNoise 6.0.0 supports Python 3.7 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
