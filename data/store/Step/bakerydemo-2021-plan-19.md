---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 19
name: bakerydemo-2021-plan-19
status: todo
summary: "Upgrade: Wagtail 4.2 → 5.0"
track: server
untested: false
unverified: false
why: |-
  Wagtail 4.2 is past end of life (2023-08-01). Must happen before step 20: Wagtail 4.2.4 does not support Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 5.0 is a stepping stone.
BECAUSE:
  - reason: Wagtail 4.2 does not support Django 4.2
    source: https://pypi.org/project/wagtail/4.2.4/
    target: "[[Release/django-4.2]]"
  - reason: end of life 2023-08-01
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-4.2]]"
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
  - "[[Step/bakerydemo-2021-plan-20]]"
---

Why now:
- Wagtail 4.2 is past end of life (2023-08-01).
- Must happen before step 20: Wagtail 4.2.4 does not support Django 4.2 (declares Django 3.2, 4.0, 4.1; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 5.0 is a stepping stone.

Declared compatible:
- Wagtail 5.0.5 supports Django 4.1 (classifier).
- Wagtail 5.0.5 supports Python 3.10 (classifier).
