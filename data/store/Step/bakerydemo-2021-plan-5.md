---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 5
name: bakerydemo-2021-plan-5
status: todo
summary: "Upgrade: WhiteNoise 5.0 → 6.0"
track: server
untested: false
unverified: false
why: |-
  Why not WhiteNoise 6.1.0: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0; evidence: classifier).
BECAUSE:
  - reason: WhiteNoise 6.1 does not support Django 3.1
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/whitenoise-6.1]]"
FROM:
  - "[[Release/whitenoise-5.0]]"
MOVES:
  - from: whitenoise-5.0
    lockstep: false
    target: "[[Release/whitenoise-6.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-6]]"
---

Why now:
- Why not WhiteNoise 6.1.0: it does not support Django 3.1, which the stack runs at this step (it declares Django 3.2, 4.0; evidence: classifier).

Declared compatible:
- WhiteNoise 6.0.0 supports Django 3.1 (classifier).
- WhiteNoise 6.0.0 supports Python 3.7 (classifier).
