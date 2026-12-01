---
type: Step
action: upgrade
lockstep: false
n: 15
name: bakerydemo-2021-plan-15
status: todo
summary: "Upgrade: Django 4.2 → 5.2"
track: server
untested: true
why: |-
  Django 4.2 is past end of life (2026-04-07). Test this step: django-storages 1.14.6 does not declare Django 5.2 (it declares Django 3.2, 4.1, 4.2, 5.0, 5.1), but its requirements allow it. No declared plan reaches the goal.
BECAUSE:
  - reason: end of life 2026-04-07
    source: https://endoflife.date/django
    target: "[[Release/django-4.2]]"
  - reason: django-storages 1.14 does not declare Django 5.2; untested
    source: https://pypi.org/project/django-storages/1.14.6/
    target: "[[Release/django-5.2]]"
FROM:
  - "[[Release/django-4.2]]"
MOVES:
  - from: django-4.2
    lockstep: false
    target: "[[Release/django-5.2]]"
---

Why now:
- Django 4.2 is past end of life (2026-04-07).
- Test this step: django-storages 1.14.6 does not declare Django 5.2 (it declares Django 3.2, 4.1, 4.2, 5.0, 5.1), but its requirements allow it. No declared plan reaches the goal.

Safe because:
- Django 5.2.19 supports PostgreSQL 16 (django-docs).
- Django 5.2.19 supports Python 3.12 (classifier).
- django-storages 1.14.6 with Django 5.2: not declared, but allowed by its requirements (test it).
- Wagtail 7.3.4 supports Django 5.2 (classifier).
- WhiteNoise 6.12.0 supports Django 5.2 (classifier).
