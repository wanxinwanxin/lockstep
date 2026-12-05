---
type: Step
action: upgrade
breaking:
  - |-
    wagtail-6.0: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package) (https://docs.wagtail.org/en/stable/releases/6.0.html#removal-of-modeladmin-app)
bumps: []
edits:
  - wagtail==6.0.6
lockstep: false
major: []
n: 24
name: bakerydemo-2021-plan-24
outside_test:
  - |-
    wagtailfontawesome 1.1.4 declares Wagtail >=1.4.0, and came out in 2019-02, before Wagtail 6.0, a breaking release: that says nothing about 6.0
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Wagtail 5.2 → 6.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Wagtail 5.2 is past end of life (2025-05-06). Must happen before step 28: Wagtail 5.2.8 does not support Django 5.1 (declares Django 3.2, 4.1, 4.2, 5.0; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.0 is a stepping stone. Breaking release: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package). The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Wagtail 5.2 does not support Django 5.1
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/django-5.1]]"
  - reason: end of life 2025-05-06
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-5.2]]"
  - reason: |-
      breaking release: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package)
    source: https://docs.wagtail.org/en/stable/releases/6.0.html#removal-of-modeladmin-app
    target: "[[Release/wagtail-6.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-6.0]]"
FROM:
  - "[[Release/wagtail-5.2]]"
MOVES:
  - from: wagtail-5.2
    lockstep: false
    target: "[[Release/wagtail-6.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-25]]"
---

Pin:
- wagtail==6.0.6

Why now:
- Wagtail 5.2 is past end of life (2025-05-06).
- Must happen before step 28: Wagtail 5.2.8 does not support Django 5.1 (declares Django 3.2, 4.1, 4.2, 5.0; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.0 is a stepping stone.
- Breaking release: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package). The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Wagtail 6.0.6 supports Django 5.0 (classifier).
- Wagtail 6.0.6 supports Python 3.10 (classifier).

Test (pins outside the graph, or set aside):
- wagtailfontawesome 1.1.4 declares Wagtail >=1.4.0, and came out in 2019-02, before Wagtail 6.0, a breaking release: that says nothing about 6.0

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
