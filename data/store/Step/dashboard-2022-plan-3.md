---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==4.2.30
lockstep: false
major: []
n: 3
name: dashboard-2022-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 4.1 → 4.2"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Django 4.1 is past end of life (2023-12-01). Must happen before step 4: Django REST framework 3.17.2 does not support Django 4.1 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2023-12-01
    source: https://endoflife.date/django
    target: "[[Release/django-4.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-4.2]]"
  - reason: Django REST framework 3.17 does not support Django 4.1
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/djangorestframework-3.17]]"
FROM:
  - "[[Release/django-4.1]]"
MOVES:
  - from: django-4.1
    lockstep: false
    target: "[[Release/django-4.2]]"
THEN:
  - "[[Step/dashboard-2022-plan-4]]"
---

Pin:
- django==4.2.30

Why now:
- Django 4.1 is past end of life (2023-12-01).
- Must happen before step 4: Django REST framework 3.17.2 does not support Django 4.1 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.

Declared compatible:
- Django 4.2.30 supports PostgreSQL 14 (django-docs).
- Django 4.2.30 supports Python 3.10 (classifier).
- Django REST framework 3.15.1 supports Django 4.2 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
