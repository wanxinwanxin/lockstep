---
type: Step
action: upgrade
breaking:
  - |-
    wagtail-3.0: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change (https://docs.wagtail.org/en/stable/releases/3.0.html)
bumps: []
edits:
  - wagtail==3.0.3
lockstep: false
major: []
n: 7
name: bakerydemo-2021-plan-7
outside_test:
  - |-
    wagtailfontawesome 1.1.4 declares Wagtail >=1.4.0, and came out in 2019-02, before Wagtail 3.0, a breaking release: that says nothing about 3.0
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 2.16 → 3.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 2.16 is past end of life (2022-08-01). Must happen before step 17: Wagtail 2.16.3 does not support Django 4.1 (declares Django 3.2, 4.0; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 3.0 is a stepping stone. Breaking release: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Wagtail 2.16 does not support Django 4.1
    source: https://pypi.org/project/wagtail/2.16.3/
    target: "[[Release/django-4.1]]"
  - reason: end of life 2022-08-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-2.16]]"
  - reason: |-
      breaking release: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change
    source: https://docs.wagtail.org/en/stable/releases/3.0.html
    target: "[[Release/wagtail-3.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-3.0]]"
FROM:
  - "[[Release/wagtail-2.16]]"
MOVES:
  - from: wagtail-2.16
    lockstep: false
    target: "[[Release/wagtail-3.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-8]]"
---

Pin:
- wagtail==3.0.3

Why now:
- Wagtail 2.16 is past end of life (2022-08-01).
- Must happen before step 17: Wagtail 2.16.3 does not support Django 4.1 (declares Django 3.2, 4.0; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 3.0 is a stepping stone.
- Breaking release: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Wagtail 3.0.3 supports Django 3.2 (classifier).
- Wagtail 3.0.3 supports Python 3.7 (classifier).

Test (pins outside the graph, or set aside):
- wagtailfontawesome 1.1.4 declares Wagtail >=1.4.0, and came out in 2019-02, before Wagtail 3.0, a breaking release: that says nothing about 3.0

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
