---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==7.0.10
lockstep: false
major:
  - wagtail-7.0
n: 33
name: bakerydemo-2021-plan-33
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 6.4 → 7.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 6.4 is past end of life (2025-08-04). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.0 is a stepping stone. Major version: Wagtail 6.4 → Wagtail 7.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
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
  - "[[Step/bakerydemo-2021-plan-34]]"
---

Pin:
- wagtail==7.0.10

Why now:
- Wagtail 6.4 is past end of life (2025-08-04).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 7.0 is a stepping stone.
- Major version: Wagtail 6.4 → Wagtail 7.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Wagtail 7.0.10 supports Django 5.1 (classifier).
- Wagtail 7.0.10 supports Python 3.12 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
