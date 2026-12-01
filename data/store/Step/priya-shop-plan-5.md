---
type: Step
action: lockstep
lockstep: true
n: 5
name: priya-shop-plan-5
status: todo
summary: |-
  Upgrade: Django 3.2 → 4.2 — in lockstep with Django REST framework 3.14 → 3.17
track: server
why: |-
  Django 3.2 is past end of life (2024-04-01). Django upgrades go one LTS at a time, so Django 4.2 is a stepping stone. Lockstep: Django REST framework 3.14.0 does not support Django 4.2 (declares Django 3.0–4.1 (Django 3.0, 3.1, 3.2, 4.0, 4.1); classifier); Django REST framework 3.17.2 does not support Django 3.2 (declares Django 4.2–6.0 (Django 4.2, 5.0, 5.1, 5.2, 6.0); classifier) — so both change in one deploy.
BECAUSE:
  - reason: end of life 2024-04-01
    source: https://endoflife.date/django
    target: "[[Release/django-3.2]]"
  - reason: |-
      Lockstep: Django REST framework 3.14.0 does not support Django 4.2 (declares Django 3.0–4.1 (Django 3.0, 3.1, 3.2, 4.0, 4.1); classifier); Django REST framework 3.17.2 does not support Django 3.2 (declares Django 4.2–6.0 (Django 4.2, 5.0, 5.1, 5.2, 6.0); classifier) — so both change in one deploy.
    source: ""
    target: "[[Release/djangorestframework-3.14]]"
FROM:
  - "[[Release/django-3.2]]"
  - "[[Release/djangorestframework-3.14]]"
MOVES:
  - from: django-3.2
    lockstep: false
    target: "[[Release/django-4.2]]"
  - from: djangorestframework-3.14
    lockstep: true
    target: "[[Release/djangorestframework-3.17]]"
THEN:
  - "[[Step/priya-shop-plan-6]]"
---

Why now:
- Django 3.2 is past end of life (2024-04-01).
- Django upgrades go one LTS at a time, so Django 4.2 is a stepping stone.
- Lockstep: Django REST framework 3.14.0 does not support Django 4.2 (declares Django 3.0–4.1 (Django 3.0, 3.1, 3.2, 4.0, 4.1); classifier); Django REST framework 3.17.2 does not support Django 3.2 (declares Django 4.2–6.0 (Django 4.2, 5.0, 5.1, 5.2, 6.0); classifier) — so both change in one deploy.

Safe because:
- Django 4.2.30 supports Python 3.10 (classifier).
- Django 4.2.30 supports PostgreSQL 14 (django-docs).
- Django REST framework 3.17.2 supports Django 4.2 (classifier).
- Django REST framework 3.17.2 supports Python 3.10 (classifier).
