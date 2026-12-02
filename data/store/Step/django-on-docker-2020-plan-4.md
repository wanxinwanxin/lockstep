---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==3.2.25
lockstep: false
major: []
n: 4
name: django-on-docker-2020-plan-4
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 3.1 → 3.2"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Django 3.1 is past end of life (2021-12-07). Must happen before step 8: Django 3.1.14 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 3.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2021-12-07
    source: https://endoflife.date/django
    target: "[[Release/django-3.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-3.2]]"
  - reason: Django 3.1 does not support Python 3.12
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/django-3.1]]"
MOVES:
  - from: django-3.1
    lockstep: false
    target: "[[Release/django-3.2]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-5]]"
---

Pin:
- django==3.2.25

Why now:
- Django 3.1 is past end of life (2021-12-07).
- Must happen before step 8: Django 3.1.14 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 3.2 is a stepping stone.

Declared compatible:
- Django 3.2.25 supports PostgreSQL 12 (django-docs).
- Django 3.2.25 supports Python 3.8 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
