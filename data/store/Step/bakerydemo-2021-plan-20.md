---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - whitenoise==6.12.0
lockstep: false
major: []
n: 20
name: bakerydemo-2021-plan-20
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: WhiteNoise 6.7 → 6.12"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 31: WhiteNoise 6.7.0 does not declare Django 5.2 (declares Django 3.2, 4.0, 4.1, 4.2, 5.0, 5.1; evidence: classifier). Its requirements allow that pair, but the plan avoids undeclared pairs where it can.
BECAUSE:
  - reason: WhiteNoise 6.7 does not declare Django 5.2
    source: https://pypi.org/project/whitenoise/6.7.0/
    target: "[[Release/django-5.2]]"
FROM:
  - "[[Release/whitenoise-6.7]]"
MOVES:
  - from: whitenoise-6.7
    lockstep: false
    target: "[[Release/whitenoise-6.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-21]]"
---

Pin:
- whitenoise==6.12.0

Why now:
- Must happen before step 31: WhiteNoise 6.7.0 does not declare Django 5.2 (declares Django 3.2, 4.0, 4.1, 4.2, 5.0, 5.1; evidence: classifier). Its requirements allow that pair, but the plan avoids undeclared pairs where it can.

Declared compatible:
- WhiteNoise 6.12.0 supports Django 4.2 (classifier).
- WhiteNoise 6.12.0 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
