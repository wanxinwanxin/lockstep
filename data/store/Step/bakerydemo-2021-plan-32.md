---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==6.4.2
lockstep: false
major: []
n: 32
name: bakerydemo-2021-plan-32
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 6.3 → 6.4"
track: server
unchecked_pins: []
untested: false
unverified: false
why: Wagtail 6.3 is past end of life (2026-05-01). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.4 is a stepping stone.
BECAUSE:
  - reason: end of life 2026-05-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-6.3]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-6.4]]"
FROM:
  - "[[Release/wagtail-6.3]]"
MOVES:
  - from: wagtail-6.3
    lockstep: false
    target: "[[Release/wagtail-6.4]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-33]]"
---

Pin:
- wagtail==6.4.2

Why now:
- Wagtail 6.3 is past end of life (2026-05-01).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.4 is a stepping stone.

Declared compatible:
- Wagtail 6.4.2 supports Django 5.1 (classifier).
- Wagtail 6.4.2 supports Python 3.12 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
