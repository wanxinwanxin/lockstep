---
type: Step
action: upgrade
lockstep: false
n: 13
name: bakerydemo-2021-plan-13
status: todo
summary: "Upgrade: Wagtail 6.0 → 7.3"
track: server
untested: false
why: Keeps the later steps compatible.
FROM:
  - "[[Release/wagtail-6.0]]"
MOVES:
  - from: wagtail-6.0
    lockstep: false
    target: "[[Release/wagtail-7.3]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-14]]"
---

Why now:
- Keeps the later steps compatible.

Safe because:
- Wagtail 7.3.4 supports Django 4.2 (classifier).
- Wagtail 7.3.4 supports Python 3.12 (classifier).
