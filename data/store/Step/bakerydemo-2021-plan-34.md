---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==7.3.4
lockstep: false
major: []
n: 34
name: bakerydemo-2021-plan-34
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 7.2 → 7.3"
track: server
unchecked_pins: []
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
  - "[[Step/bakerydemo-2021-plan-35]]"
---

Pin:
- wagtail==7.3.4

Why now:
- Wagtail 7.2 is past end of life (2026-05-04).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.3 is a stepping stone.

Declared compatible:
- Wagtail 7.3.4 supports Django 5.2 (classifier).
- Wagtail 7.3.4 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
