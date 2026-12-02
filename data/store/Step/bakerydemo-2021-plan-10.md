---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django-storages==1.13.2
lockstep: false
major: []
n: 10
name: bakerydemo-2021-plan-10
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: django-storages 1.12 → 1.13"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 12: django-storages 1.12.3 does not declare Django 4.0 (declares Django 2.2, 3.0, 3.1, 3.2; evidence: classifier). Its requirements allow that pair, but the plan avoids undeclared pairs where it can.
BECAUSE:
  - reason: django-storages 1.12 does not declare Django 4.0
    source: https://pypi.org/project/django-storages/1.12.3/
    target: "[[Release/django-4.0]]"
FROM:
  - "[[Release/django-storages-1.12]]"
MOVES:
  - from: django-storages-1.12
    lockstep: false
    target: "[[Release/django-storages-1.13]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-11]]"
---

Pin:
- django-storages==1.13.2

Why now:
- Must happen before step 12: django-storages 1.12.3 does not declare Django 4.0 (declares Django 2.2, 3.0, 3.1, 3.2; evidence: classifier). Its requirements allow that pair, but the plan avoids undeclared pairs where it can.

Declared compatible:
- django-storages 1.13.2 supports Django 3.2 (classifier).
- django-storages 1.13.2 supports Python 3.7 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
