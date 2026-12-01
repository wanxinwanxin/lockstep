---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 9
name: bakerydemo-2021-plan-9
status: todo
summary: "Upgrade: Wagtail 3.0 → 4.0"
track: server
untested: false
unverified: false
why: |-
  Wagtail 3.0 is past end of life (2022-11-01). Must happen before step 15: Wagtail 3.0.3 does not support Django 4.1 (declares Django 3.2, 4.0; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 4.0 is a stepping stone.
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
  - "[[Step/bakerydemo-2021-plan-10]]"
---

Why now:
- Wagtail 3.0 is past end of life (2022-11-01).
- Must happen before step 15: Wagtail 3.0.3 does not support Django 4.1 (declares Django 3.2, 4.0; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 4.0 is a stepping stone.

Declared compatible:
- Wagtail 4.0.4 supports Django 3.2 (classifier).
- Wagtail 4.0.4 supports Python 3.7 (classifier).
