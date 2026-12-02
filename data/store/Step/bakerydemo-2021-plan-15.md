---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django-storages==1.14.6
lockstep: false
major: []
n: 15
name: bakerydemo-2021-plan-15
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: django-storages 1.13 → 1.14"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 19: django-storages 1.13.2 does not declare Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier). Its requirements allow that pair, but the plan avoids undeclared pairs where it can.
BECAUSE:
  - reason: django-storages 1.13 does not declare Django 4.2
    source: https://pypi.org/project/django-storages/1.13.2/
    target: "[[Release/django-4.2]]"
FROM:
  - "[[Release/django-storages-1.13]]"
MOVES:
  - from: django-storages-1.13
    lockstep: false
    target: "[[Release/django-storages-1.14]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-16]]"
---

Pin:
- django-storages==1.14.6

Why now:
- Must happen before step 19: django-storages 1.13.2 does not declare Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier). Its requirements allow that pair, but the plan avoids undeclared pairs where it can.

Declared compatible:
- django-storages 1.14.6 supports Django 4.1 (classifier).
- django-storages 1.14.6 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
