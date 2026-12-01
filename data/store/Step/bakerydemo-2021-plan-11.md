---
type: Step
action: upgrade
lockstep: false
n: 11
name: bakerydemo-2021-plan-11
status: todo
summary: "Upgrade: Wagtail 5.2 → 6.0"
track: server
untested: false
why: |-
  Must happen before step 15: Wagtail 5.2.8 does not support Django 5.2 (declares Django 3.2, 4.1, 4.2, 5.0; evidence: classifier).
BECAUSE:
  - reason: Wagtail 5.2 does not support Django 5.2
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/django-5.2]]"
FROM:
  - "[[Release/wagtail-5.2]]"
MOVES:
  - from: wagtail-5.2
    lockstep: false
    target: "[[Release/wagtail-6.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-12]]"
---

Why now:
- Must happen before step 15: Wagtail 5.2.8 does not support Django 5.2 (declares Django 3.2, 4.1, 4.2, 5.0; evidence: classifier).

Safe because:
- Wagtail 6.0.6 supports Django 4.2 (classifier).
- Wagtail 6.0.6 supports Python 3.8 (classifier).
