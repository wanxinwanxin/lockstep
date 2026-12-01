---
type: Step
action: upgrade
lockstep: false
n: 34
name: bakerydemo-2021-plan-34
status: todo
summary: "Upgrade: WhiteNoise 6.7 → 6.12"
track: server
untested: false
why: Keeps the later steps compatible.
FROM:
  - "[[Release/whitenoise-6.7]]"
MOVES:
  - from: whitenoise-6.7
    lockstep: false
    target: "[[Release/whitenoise-6.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-35]]"
---

Why now:
- Keeps the later steps compatible.

Safe because:
- WhiteNoise 6.12.0 supports Django 5.1 (classifier).
- WhiteNoise 6.12.0 supports Python 3.12 (classifier).
