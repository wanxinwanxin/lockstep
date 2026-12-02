---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 21
name: bakerydemo-2021-plan-21
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: WhiteNoise 6.7 → 6.12"
track: server
unchecked_pins: []
untested: false
unverified: false
why: Keeps the later steps compatible.
FROM:
  - "[[Release/whitenoise-6.7]]"
MOVES:
  - from: whitenoise-6.7
    lockstep: false
    target: "[[Release/whitenoise-6.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-22]]"
---

Why now:
- Keeps the later steps compatible.

Declared compatible:
- WhiteNoise 6.12.0 supports Django 4.2 (classifier).
- WhiteNoise 6.12.0 supports Python 3.10 (classifier).

Resolver:
- uv resolves this step's whole pin set
