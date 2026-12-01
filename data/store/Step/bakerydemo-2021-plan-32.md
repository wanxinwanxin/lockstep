---
type: Step
action: upgrade
lockstep: false
n: 32
name: bakerydemo-2021-plan-32
status: todo
summary: "Upgrade: Wagtail 7.0 → 7.1"
track: server
untested: false
why: Wagtail 7.0 is past end of life (2026-11-02). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.1 is a stepping stone.
BECAUSE:
  - reason: end of life 2026-11-02
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-7.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-7.1]]"
FROM:
  - "[[Release/wagtail-7.0]]"
MOVES:
  - from: wagtail-7.0
    lockstep: false
    target: "[[Release/wagtail-7.1]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-33]]"
---

Why now:
- Wagtail 7.0 is past end of life (2026-11-02).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.1 is a stepping stone.

Safe because:
- Wagtail 7.1.3 supports Django 5.1 (classifier).
- Wagtail 7.1.3 supports Python 3.12 (classifier).
