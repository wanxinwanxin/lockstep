---
type: Step
action: upgrade
n: 7
name: priya-shop-plan-7
status: todo
summary: "Upgrade: Django REST framework 3.15 → 3.17"
why: |-
  Must happen before step 8: Django REST framework 3.15.2 does not support Django 5.2 (declares Django 4.2–5.0 (Django 4.2, 5.0); evidence: classifier).
BECAUSE:
  - reason: Django REST framework 3.15 does not support Django 5.2
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/django-5.2]]"
FROM:
  - "[[Release/djangorestframework-3.15]]"
MOVES:
  - from: djangorestframework-3.15
    target: "[[Release/djangorestframework-3.17]]"
THEN:
  - "[[Step/priya-shop-plan-8]]"
---

Why now:
- Must happen before step 8: Django REST framework 3.15.2 does not support Django 5.2 (declares Django 4.2–5.0 (Django 4.2, 5.0); evidence: classifier).

Safe because:
- Django REST framework 3.17.2 supports Python 3.12 (classifier).
- Django REST framework 3.17.2 supports Django 4.2 (classifier).
