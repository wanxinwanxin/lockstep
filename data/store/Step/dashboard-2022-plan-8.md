---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==5.2.19
lockstep: false
major: []
n: 8
name: dashboard-2022-plan-8
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 5.1 → 5.2"
track: server
unchecked_pins: []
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
  - "[[Step/dashboard-2022-plan-9]]"
---

Pin:
- django==5.2.19

Why now:
- Django 5.1 is past end of life (2025-12-03).

Declared compatible:
- Django 5.2.19 supports PostgreSQL 14 (django-docs).
- Django 5.2.19 supports Python 3.10 (classifier).
- Django REST framework 3.16.1 supports Django 5.2 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
