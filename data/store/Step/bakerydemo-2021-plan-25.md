---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==6.1.3
lockstep: false
major: []
n: 25
name: bakerydemo-2021-plan-25
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 6.0 → 6.1"
track: server
unchecked_pins: []
untested: false
unverified: false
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
  - "[[Step/bakerydemo-2021-plan-26]]"
---

Pin:
- wagtail==6.1.3

Why now:
- Wagtail 6.0 is past end of life (2024-08-01).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.1 is a stepping stone.

Declared compatible:
- Wagtail 6.1.3 supports Django 5.0 (classifier).
- Wagtail 6.1.3 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
