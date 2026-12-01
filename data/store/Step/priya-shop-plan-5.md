---
type: Step
action: upgrade
lockstep: false
n: 5
name: priya-shop-plan-5
status: todo
summary: "Upgrade: Django REST framework 3.12 → 3.15.1"
track: server
untested: false
why: |-
  Must happen before step 6: Django REST framework 3.12.4 does not support Django 4.0 (declares Django 2.2, 3.0, 3.1; evidence: classifier).
BECAUSE:
  - reason: Django REST framework 3.12 does not support Django 4.0
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/django-4.0]]"
FROM:
  - "[[Release/djangorestframework-3.12]]"
MOVES:
  - from: djangorestframework-3.12
    lockstep: false
    target: "[[Release/djangorestframework-3.15.1]]"
THEN:
  - "[[Step/priya-shop-plan-6]]"
---

Why now:
- Must happen before step 6: Django REST framework 3.12.4 does not support Django 4.0 (declares Django 2.2, 3.0, 3.1; evidence: classifier).

Safe because:
- Django REST framework 3.15.1 supports Django 3.2 (classifier).
- Django REST framework 3.15.1 supports Python 3.8 (classifier).
