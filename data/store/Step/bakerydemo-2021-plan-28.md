---
type: Step
action: upgrade
lockstep: false
n: 28
name: bakerydemo-2021-plan-28
status: todo
summary: "Upgrade: Wagtail 6.2 → 6.3"
track: server
untested: false
why: |-
  Wagtail 6.2 is past end of life (2025-02-03). Must happen before step 35: Wagtail 6.2.4 does not support Django 5.2 (declares Django 4.2, 5.0; evidence: classifier). Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.3 is a stepping stone.
BECAUSE:
  - reason: Wagtail 6.2 does not support Django 5.2
    source: https://pypi.org/project/wagtail/6.2.4/
    target: "[[Release/django-5.2]]"
  - reason: end of life 2025-02-03
    source: https://endoflife.date/wagtail
    target: "[[Release/wagtail-6.2]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.wagtail.org/en/stable/releases/upgrading.html
    target: "[[Release/wagtail-6.3]]"
FROM:
  - "[[Release/wagtail-6.2]]"
MOVES:
  - from: wagtail-6.2
    lockstep: false
    target: "[[Release/wagtail-6.3]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-29]]"
---

Why now:
- Wagtail 6.2 is past end of life (2025-02-03).
- Must happen before step 35: Wagtail 6.2.4 does not support Django 5.2 (declares Django 4.2, 5.0; evidence: classifier).
- Wagtail's docs recommend upgrading one feature release at a time, so Wagtail 6.3 is a stepping stone.

Safe because:
- Wagtail 6.3.8 supports Django 5.0 (classifier).
- Wagtail 6.3.8 supports Python 3.12 (classifier).
