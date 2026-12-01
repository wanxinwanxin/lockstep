---
type: Step
action: upgrade
lockstep: false
n: 5
name: bakerydemo-2021-plan-5
status: todo
summary: "Upgrade: WhiteNoise 5.0 → 6.0"
track: server
untested: false
why: Keeps the later steps compatible.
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
- Keeps the later steps compatible.

Safe because:
- WhiteNoise 6.0.0 supports Django 3.1 (classifier).
- WhiteNoise 6.0.0 supports Python 3.7 (classifier).
