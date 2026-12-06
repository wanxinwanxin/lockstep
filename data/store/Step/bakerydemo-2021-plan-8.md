---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==4.0.4
lockstep: false
major:
  - wagtail-4.0
n: 8
name: bakerydemo-2021-plan-8
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 3.0 → 4.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 3.0 is past end of life (2022-11-01). Must happen before step 17: Wagtail 3.0.3 does not support Django 4.1 (declares Django 3.2, 4.0; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 4.0 is a stepping stone. Major version: Wagtail 3.0 → Wagtail 4.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Wagtail 3.0 does not support Django 4.1
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-4.1]]"
  - reason: end of life 2022-11-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-3.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-4.0]]"
FROM:
  - "[[Release/wagtail-3.0]]"
MOVES:
  - from: wagtail-3.0
    lockstep: false
    target: "[[Release/wagtail-4.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-9]]"
---

Pin:
- wagtail==4.0.4

Why now:
- Wagtail 3.0 is past end of life (2022-11-01).
- Must happen before step 17: Wagtail 3.0.3 does not support Django 4.1 (declares Django 3.2, 4.0; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 4.0 is a stepping stone.
- Major version: Wagtail 3.0 → Wagtail 4.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Wagtail 4.0.4 supports Django 3.2 (classifier).
- Wagtail 4.0.4 supports Python 3.7 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
