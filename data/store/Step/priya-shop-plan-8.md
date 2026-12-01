---
type: Step
action: upgrade
lockstep: false
n: 8
name: priya-shop-plan-8
status: todo
summary: "Upgrade: Django 4.2 → 5.2"
track: server
untested: false
why: Django 4.2 is past end of life (2026-04-07).
BECAUSE:
  - reason: end of life 2026-04-07
    source: https://endoflife.date/django
    target: "[[Release/django-4.2]]"
FROM:
  - "[[Release/django-4.2]]"
MOVES:
  - from: django-4.2
    lockstep: false
    target: "[[Release/django-5.2]]"
THEN:
  - "[[Step/priya-shop-plan-9]]"
---

Why now:
- Django 4.2 is past end of life (2026-04-07).

Safe because:
- Django 5.2.19 supports PostgreSQL 14 (django-docs).
- Django 5.2.19 supports Python 3.10 (classifier).
- Django REST framework 3.17.2 supports Django 5.2 (classifier).
