---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 4
name: bakerydemo-2021-plan-4
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: django-storages 1.8 → 1.12"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Why not django-storages 1.13.2: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0, 4.1; evidence: classifier).
BECAUSE:
  - reason: django-storages 1.13 does not support Django 3.1
    source: https://pypi.org/project/django-storages/1.13.2/
    target: "[[Release/django-storages-1.13]]"
FROM:
  - "[[Release/django-storages-1.8]]"
MOVES:
  - from: django-storages-1.8
    lockstep: false
    target: "[[Release/django-storages-1.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-5]]"
---

Why now:
- Why not django-storages 1.13.2: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0, 4.1; evidence: classifier).

Declared compatible:
- django-storages 1.12.3 supports Django 3.1 (classifier).
- django-storages 1.12.3 supports Python 3.7 (classifier).

Resolver:
- uv resolves this step's whole pin set
