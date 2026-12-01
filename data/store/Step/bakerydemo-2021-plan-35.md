---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 35
name: bakerydemo-2021-plan-35
status: todo
summary: "Upgrade: Wagtail 7.2 → 7.3"
track: server
untested: false
unverified: false
why: Wagtail 7.2 is past end of life (2026-05-04). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.3 is a stepping stone.
BECAUSE:
  - reason: end of life 2026-05-04
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-7.2]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-7.3]]"
FROM:
  - "[[Release/wagtail-7.2]]"
MOVES:
  - from: wagtail-7.2
    lockstep: false
    target: "[[Release/wagtail-7.3]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-36]]"
---

Why now:
- Wagtail 7.2 is past end of life (2026-05-04).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.3 is a stepping stone.

Declared compatible:
- Wagtail 7.3.4 supports Django 5.2 (classifier).
- Wagtail 7.3.4 supports Python 3.10 (classifier).
