---
type: Step
action: lockstep
n: 3
name: priya-shop-plan-3
status: todo
summary: |-
  Upgrade: Django 3.2 → 4.2 — in lockstep with Django REST framework 3.12 → 3.15
why: |-
  Django 3.2 is past end of life (2024-04-01). Django upgrades go one LTS at a time, so Django 4.2 is a stepping stone. Lockstep: Django REST framework 3.12.4 does not support Django 4.2 (declares Django 2.2–3.1 (Django 2.2, 3.0, 3.1); classifier); Django REST framework 3.15.2 does not support Django 3.2 (declares Django 4.2–5.0 (Django 4.2, 5.0); classifier) — so both change in one deploy.
BECAUSE:
  - reason: end of life 2024-04-01
    source: https://endoflife.date/django
    target: "[[Release/django-3.2]]"
  - reason: |-
      Lockstep: Django REST framework 3.12.4 does not support Django 4.2 (declares Django 2.2–3.1 (Django 2.2, 3.0, 3.1); classifier); Django REST framework 3.15.2 does not support Django 3.2 (declares Django 4.2–5.0 (Django 4.2, 5.0); classifier) — so both change in one deploy.
    source: ""
    target: "[[Release/djangorestframework-3.12]]"
FROM:
  - "[[Release/django-3.2]]"
  - "[[Release/djangorestframework-3.12]]"
MOVES:
  - from: django-3.2
    target: "[[Release/django-4.2]]"
  - from: djangorestframework-3.12
    target: "[[Release/djangorestframework-3.15]]"
THEN:
  - "[[Step/priya-shop-plan-4]]"
---

Why now:
- Django 3.2 is past end of life (2024-04-01).
- Django upgrades go one LTS at a time, so Django 4.2 is a stepping stone.
- Lockstep: Django REST framework 3.12.4 does not support Django 4.2 (declares Django 2.2–3.1 (Django 2.2, 3.0, 3.1); classifier); Django REST framework 3.15.2 does not support Django 3.2 (declares Django 4.2–5.0 (Django 4.2, 5.0); classifier) — so both change in one deploy.

Safe because:
- Django 4.2.30 supports Python 3.8 (classifier).
- Django 4.2.30 supports PostgreSQL 12 (django-docs).
- Django REST framework 3.15.2 supports Django 4.2 (classifier).
- Django REST framework 3.15.2 supports Python 3.8 (classifier).
