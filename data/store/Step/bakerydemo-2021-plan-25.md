---
type: Step
action: upgrade
lockstep: false
n: 25
name: bakerydemo-2021-plan-25
status: todo
summary: "Upgrade: Wagtail 6.1 → 6.2"
track: server
untested: false
why: Wagtail 6.1 is past end of life (2024-11-01). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2024-11-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-6.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-6.2]]"
FROM:
  - "[[Release/wagtail-6.1]]"
MOVES:
  - from: wagtail-6.1
    lockstep: false
    target: "[[Release/wagtail-6.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-26]]"
---

Why now:
- Wagtail 6.1 is past end of life (2024-11-01).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.2 is a stepping stone.

Safe because:
- Wagtail 6.2.4 supports Django 4.2 (classifier).
- Wagtail 6.2.4 supports Python 3.8 (classifier).
