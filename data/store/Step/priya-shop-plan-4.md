---
type: Step
action: upgrade
lockstep: false
n: 4
name: priya-shop-plan-4
status: todo
summary: "Upgrade: Django REST framework 3.12 → 3.14"
track: server
untested: false
why: |-
  Must happen before step 5: Django REST framework 3.12.4 does not support Python 3.10 (declares Python 3.6–3.9; evidence: classifier).
BECAUSE:
  - reason: Django REST framework 3.12 does not support Python 3.10
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/python-3.10]]"
FROM:
  - "[[Release/djangorestframework-3.12]]"
MOVES:
  - from: djangorestframework-3.12
    lockstep: false
    target: "[[Release/djangorestframework-3.14]]"
THEN:
  - "[[Step/priya-shop-plan-5]]"
---

Why now:
- Must happen before step 5: Django REST framework 3.12.4 does not support Python 3.10 (declares Python 3.6–3.9; evidence: classifier).

Safe because:
- Django REST framework 3.14.0 supports Django 3.2 (classifier).
- Django REST framework 3.14.0 supports Python 3.8 (classifier).
