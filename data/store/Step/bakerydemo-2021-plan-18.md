---
type: Step
action: upgrade
breaking:
  - |-
    wagtail-5.0: Wagtail 5.0 removed the module paths deprecated in 3.0 (wagtail.core, wagtail.admin.edit_handlers, ...) (https://docs.wagtail.org/en/stable/releases/5.0.html#removal-of-deprecated-features)
bumps: []
edits:
  - wagtail==5.0.5
lockstep: false
major: []
n: 18
name: bakerydemo-2021-plan-18
outside_test:
  - |-
    wagtailfontawesome 1.1.4 declares Wagtail >=1.4.0, and came out in 2019-02, before Wagtail 5.0, a breaking release: that says nothing about 5.0
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 4.2 → 5.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 4.2 is past end of life (2023-08-01). Must happen before step 19: Wagtail 4.2.4 does not support Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 5.0 is a stepping stone. Breaking release: Wagtail 5.0 removed the module paths deprecated in 3.0 (wagtail.core, wagtail.admin.edit_handlers, ...). The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Wagtail 4.2 does not support Django 4.2
    source: https://pypi.org/project/wagtail/4.2.4/
    target: "[[Release/django-4.2]]"
  - reason: end of life 2023-08-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-4.2]]"
  - reason: |-
      breaking release: Wagtail 5.0 removed the module paths deprecated in 3.0 (wagtail.core, wagtail.admin.edit_handlers, ...)
    source: https://docs.wagtail.org/en/stable/releases/5.0.html#removal-of-deprecated-features
    target: "[[Release/wagtail-5.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-5.0]]"
FROM:
  - "[[Release/wagtail-4.2]]"
MOVES:
  - from: wagtail-4.2
    lockstep: false
    target: "[[Release/wagtail-5.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-19]]"
---

Pin:
- wagtail==5.0.5

Why now:
- Wagtail 4.2 is past end of life (2023-08-01).
- Must happen before step 19: Wagtail 4.2.4 does not support Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 5.0 is a stepping stone.
- Breaking release: Wagtail 5.0 removed the module paths deprecated in 3.0 (wagtail.core, wagtail.admin.edit_handlers, ...). The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Wagtail 5.0.5 supports Django 4.1 (classifier).
- Wagtail 5.0.5 supports Python 3.10 (classifier).

Test (pins outside the graph, or set aside):
- wagtailfontawesome 1.1.4 declares Wagtail >=1.4.0, and came out in 2019-02, before Wagtail 5.0, a breaking release: that says nothing about 5.0

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
