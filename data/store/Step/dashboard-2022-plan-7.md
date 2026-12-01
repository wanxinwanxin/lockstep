---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 7
name: dashboard-2022-plan-7
status: todo
summary: "Upgrade: Django 4.2 → 5.0"
track: server
untested: false
unverified: false
why: Django 4.2 is past end of life (2026-04-07). Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone.
BECAUSE:
  - reason: end of life 2026-04-07
    source: https://endoflife.date/django
    target: "[[Release/django-4.2]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-5.0]]"
FROM:
  - "[[Release/django-4.2]]"
MOVES:
  - from: django-4.2
    lockstep: false
    target: "[[Release/django-5.0]]"
THEN:
  - "[[Step/dashboard-2022-plan-8]]"
---

Why now:
- Django 4.2 is past end of life (2026-04-07).
- Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone.

Declared compatible:
- Django 5.0.14 supports PostgreSQL 14 (django-docs).
- Django 5.0.14 supports Python 3.10 (classifier).
- Django REST framework 3.17.2 supports Django 5.0 (classifier).
