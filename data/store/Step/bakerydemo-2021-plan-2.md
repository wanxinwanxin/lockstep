---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==2.14.2
lockstep: false
major: []
n: 2
name: bakerydemo-2021-plan-2
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 2.13 → 2.14"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 2.13 is past end of life (2021-11-04). Must happen before step 14: Wagtail 2.13.5 does not support Django 4.0 (declares Django 2.2, 3.0, 3.1, 3.2; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 2.14 is a stepping stone.
BECAUSE:
  - reason: Wagtail 2.13 does not support Django 4.0
    source: https://pypi.org/project/wagtail/2.13.5/
    target: "[[Release/django-4.0]]"
  - reason: end of life 2021-11-04
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-2.13]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-2.14]]"
FROM:
  - "[[Release/wagtail-2.13]]"
MOVES:
  - from: wagtail-2.13
    lockstep: false
    target: "[[Release/wagtail-2.14]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-3]]"
---

Pin:
- wagtail==2.14.2

Why now:
- Wagtail 2.13 is past end of life (2021-11-04).
- Must happen before step 14: Wagtail 2.13.5 does not support Django 4.0 (declares Django 2.2, 3.0, 3.1, 3.2; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 2.14 is a stepping stone.

Declared compatible:
- Wagtail 2.14.2 supports Django 3.1 (classifier).
- Wagtail 2.14.2 supports Python 3.7 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
