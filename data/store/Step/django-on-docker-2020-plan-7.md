---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==4.2.30
lockstep: false
major: []
n: 7
name: django-on-docker-2020-plan-7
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
  Django 4.1 is past end of life (2023-12-01). Must happen before step 8: Django 4.1.13 does not support Python 3.12 (declares Python 3.8–3.11; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2023-12-01
    source: https://endoflife.date/django
    target: "[[Release/django-4.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-4.2]]"
  - reason: Django 4.1 does not support Python 3.12
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/django-4.1]]"
MOVES:
  - from: django-4.1
    lockstep: false
    target: "[[Release/django-4.2]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-8]]"
---

Pin:
- django==4.2.30

Why now:
- Django 4.1 is past end of life (2023-12-01).
- Must happen before step 8: Django 4.1.13 does not support Python 3.12 (declares Python 3.8–3.11; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.

Declared compatible:
- Django 4.2.30 supports PostgreSQL 12 (django-docs).
- Django 4.2.30 supports Python 3.8 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
