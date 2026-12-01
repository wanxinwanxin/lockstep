---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 9
name: dashboard-2022-plan-9
status: todo
summary: "Upgrade: Django 5.1 → 5.2"
track: server
untested: false
unverified: false
why: Django 5.1 is past end of life (2025-12-03).
BECAUSE:
  - reason: end of life 2025-12-03
    source: https://endoflife.date/django
    target: "[[Release/django-5.1]]"
FROM:
  - "[[Release/django-5.1]]"
MOVES:
  - from: django-5.1
    lockstep: false
    target: "[[Release/django-5.2]]"
THEN:
  - "[[Step/dashboard-2022-plan-10]]"
---

Why now:
- Django 5.1 is past end of life (2025-12-03).

Declared compatible:
- Django 5.2.19 supports PostgreSQL 14 (django-docs).
- Django 5.2.19 supports Python 3.10 (classifier).
- Django REST framework 3.17.2 supports Django 5.2 (classifier).
