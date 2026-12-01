---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 31
name: bakerydemo-2021-plan-31
status: todo
summary: "Upgrade: Wagtail 6.4 → 7.0"
track: server
untested: false
unverified: false
why: Wagtail 6.4 is past end of life (2025-08-04). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.0 is a stepping stone.
BECAUSE:
  - reason: end of life 2025-08-04
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-6.4]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-7.0]]"
FROM:
  - "[[Release/wagtail-6.4]]"
MOVES:
  - from: wagtail-6.4
    lockstep: false
    target: "[[Release/wagtail-7.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-32]]"
---

Why now:
- Wagtail 6.4 is past end of life (2025-08-04).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.0 is a stepping stone.

Declared compatible:
- Wagtail 7.0.10 supports Django 5.1 (classifier).
- Wagtail 7.0.10 supports Python 3.10 (classifier).
