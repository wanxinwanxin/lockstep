---
type: Step
action: upgrade
lockstep: false
n: 8
name: bakerydemo-2021-plan-8
status: todo
summary: "Upgrade: WhiteNoise 6.0 → 6.7"
track: server
untested: false
why: Keeps the later steps compatible.
FROM:
  - "[[Release/whitenoise-6.0]]"
MOVES:
  - from: whitenoise-6.0
    lockstep: false
    target: "[[Release/whitenoise-6.7]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-9]]"
---

Why now:
- Keeps the later steps compatible.

Safe because:
- WhiteNoise 6.7.0 supports Django 3.2 (classifier).
- WhiteNoise 6.7.0 supports Python 3.8 (classifier).
