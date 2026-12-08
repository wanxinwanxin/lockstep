---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==5.1.15
lockstep: false
major: []
n: 7
name: dashboard-2022-plan-7
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 5.0 → 5.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: Django 5.0 is past end of life (2025-04-02). Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone.
BECAUSE:
  - reason: end of life 2025-04-02
    source: https://endoflife.date/django
    target: "[[Release/django-5.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-5.1]]"
FROM:
  - "[[Release/django-5.0]]"
MOVES:
  - from: django-5.0
    lockstep: false
    target: "[[Release/django-5.1]]"
THEN:
  - "[[Step/dashboard-2022-plan-8]]"
---

Pin:
- django==5.1.15

Why now:
- Django 5.0 is past end of life (2025-04-02).
- Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone.

Declared compatible:
- Django 5.1.15 supports PostgreSQL 14 (django-docs).
- Django 5.1.15 supports Python 3.10 (classifier).
- Django REST framework 3.16.1 supports Django 5.1 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
