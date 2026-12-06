---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==7.2.3
lockstep: false
major: []
n: 36
name: bakerydemo-2021-plan-36
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 7.1 → 7.2"
track: server
unchecked_pins: []
untested: false
unverified: false
why: Wagtail 7.1 is past end of life (2026-02-02). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2026-02-02
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-7.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-7.2]]"
FROM:
  - "[[Release/wagtail-7.1]]"
MOVES:
  - from: wagtail-7.1
    lockstep: false
    target: "[[Release/wagtail-7.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-37]]"
---

Pin:
- wagtail==7.2.3

Why now:
- Wagtail 7.1 is past end of life (2026-02-02).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.2 is a stepping stone.

Declared compatible:
- Wagtail 7.2.3 supports Django 5.2 (classifier).
- Wagtail 7.2.3 supports Python 3.12 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
