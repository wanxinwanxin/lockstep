---
type: Step
action: upgrade
lockstep: false
n: 24
name: bakerydemo-2021-plan-24
status: todo
summary: "Upgrade: Wagtail 6.0 → 6.1"
track: server
untested: false
why: Wagtail 6.0 is past end of life (2024-08-01). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.1 is a stepping stone.
BECAUSE:
  - reason: end of life 2024-08-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-6.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-6.1]]"
FROM:
  - "[[Release/wagtail-6.0]]"
MOVES:
  - from: wagtail-6.0
    lockstep: false
    target: "[[Release/wagtail-6.1]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-25]]"
---

Why now:
- Wagtail 6.0 is past end of life (2024-08-01).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.1 is a stepping stone.

Safe because:
- Wagtail 6.1.3 supports Django 4.2 (classifier).
- Wagtail 6.1.3 supports Python 3.8 (classifier).
