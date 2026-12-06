---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - wagtail==4.1.9
lockstep: false
major: []
n: 9
name: bakerydemo-2021-plan-9
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 4.0 → 4.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 4.0 is past end of life (2023-02-01). Must happen before step 23: Wagtail 4.0.4 does not support Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 4.1 is a stepping stone.
BECAUSE:
  - reason: Wagtail 4.0 does not support Django 4.2
    source: https://pypi.org/project/wagtail/4.0.4/
    target: "[[Release/django-4.2]]"
  - reason: end of life 2023-02-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-4.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-4.1]]"
FROM:
  - "[[Release/wagtail-4.0]]"
MOVES:
  - from: wagtail-4.0
    lockstep: false
    target: "[[Release/wagtail-4.1]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-10]]"
---

Pin:
- wagtail==4.1.9

Why now:
- Wagtail 4.0 is past end of life (2023-02-01).
- Must happen before step 23: Wagtail 4.0.4 does not support Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 4.1 is a stepping stone.

Declared compatible:
- Wagtail 4.1.9 supports Django 3.2 (classifier).
- Wagtail 4.1.9 supports Python 3.7 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
