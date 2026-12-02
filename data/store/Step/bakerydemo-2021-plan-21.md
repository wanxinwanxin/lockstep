---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==5.1.3
lockstep: false
major: []
n: 21
name: bakerydemo-2021-plan-21
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 5.0 → 5.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 5.0 is past end of life (2023-11-01). Must happen before step 23: Wagtail 5.0.5 does not support Django 5.0 (declares Django 3.2, 4.1, 4.2; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 5.1 is a stepping stone.
BECAUSE:
  - reason: Wagtail 5.0 does not support Django 5.0
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/django-5.0]]"
  - reason: end of life 2023-11-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-5.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-5.1]]"
FROM:
  - "[[Release/wagtail-5.0]]"
MOVES:
  - from: wagtail-5.0
    lockstep: false
    target: "[[Release/wagtail-5.1]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-22]]"
---

Pin:
- wagtail==5.1.3

Why now:
- Wagtail 5.0 is past end of life (2023-11-01).
- Must happen before step 23: Wagtail 5.0.5 does not support Django 5.0 (declares Django 3.2, 4.1, 4.2; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 5.1 is a stepping stone.

Declared compatible:
- Wagtail 5.1.3 supports Django 4.2 (classifier).
- Wagtail 5.1.3 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
