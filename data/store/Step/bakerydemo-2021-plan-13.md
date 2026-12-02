---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - whitenoise==6.7.0
lockstep: false
major: []
n: 13
name: bakerydemo-2021-plan-13
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: WhiteNoise 6.0 → 6.7"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Why not WhiteNoise 6.8.2: it does not support Django 4.0, which the stack runs at this step (it declares Django 4.2, 5.0, 5.1; evidence: classifier).
BECAUSE:
  - reason: WhiteNoise 6.8 does not support Django 4.0
    source: https://pypi.org/project/whitenoise/6.8.2/
    target: "[[Release/whitenoise-6.8]]"
FROM:
  - "[[Release/whitenoise-6.0]]"
MOVES:
  - from: whitenoise-6.0
    lockstep: false
    target: "[[Release/whitenoise-6.7]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-14]]"
---

Pin:
- whitenoise==6.7.0

Why now:
- Why not WhiteNoise 6.8.2: it does not support Django 4.0, which the stack runs at this step (it declares Django 4.2, 5.0, 5.1; evidence: classifier).

Declared compatible:
- WhiteNoise 6.7.0 supports Django 4.0 (classifier).
- WhiteNoise 6.7.0 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
