---
type: Step
action: upgrade
lockstep: false
n: 7
name: bakerydemo-2021-plan-7
status: todo
summary: "Upgrade: Wagtail 2.13 → 5.2"
track: server
untested: false
why: |-
  Must happen before step 10: Wagtail 2.13.5 does not support Django 4.2 (declares Django 2.2, 3.0, 3.1, 3.2; evidence: classifier).
BECAUSE:
  - reason: Wagtail 2.13 does not support Django 4.2
    source: https://pypi.org/project/wagtail/2.13.5/
    target: "[[Release/django-4.2]]"
FROM:
  - "[[Release/wagtail-2.13]]"
MOVES:
  - from: wagtail-2.13
    lockstep: false
    target: "[[Release/wagtail-5.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-8]]"
---

Why now:
- Must happen before step 10: Wagtail 2.13.5 does not support Django 4.2 (declares Django 2.2, 3.0, 3.1, 3.2; evidence: classifier).

Safe because:
- Wagtail 5.2.8 supports Django 3.2 (classifier).
- Wagtail 5.2.8 supports Python 3.8 (classifier).
