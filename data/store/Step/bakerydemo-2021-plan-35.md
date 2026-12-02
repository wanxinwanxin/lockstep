---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==7.4.4
lockstep: false
major: []
n: 35
name: bakerydemo-2021-plan-35
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 7.3 → 7.4"
track: server
unchecked_pins: []
untested: false
unverified: false
why: Wagtail 7.3 is past end of life (2026-08-25).
BECAUSE:
  - reason: end of life 2026-08-25
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-7.3]]"
FROM:
  - "[[Release/wagtail-7.3]]"
MOVES:
  - from: wagtail-7.3
    lockstep: false
    target: "[[Release/wagtail-7.4]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-36]]"
---

Pin:
- wagtail==7.4.4

Why now:
- Wagtail 7.3 is past end of life (2026-08-25).

Declared compatible:
- Wagtail 7.4.4 supports Django 5.2 (classifier).
- Wagtail 7.4.4 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
