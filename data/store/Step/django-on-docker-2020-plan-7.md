---
type: Step
action: upgrade
lockstep: false
n: 7
name: django-on-docker-2020-plan-7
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
---

Why now:
- Django 4.2 is past end of life (2026-04-07).

Safe because:
- Django 5.2.19 supports PostgreSQL 16 (django-docs).
- Django 5.2.19 supports Python 3.12 (classifier).
