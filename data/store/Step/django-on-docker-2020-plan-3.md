---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 3
name: django-on-docker-2020-plan-3
status: todo
summary: "Upgrade: Django 3.0 → 3.1"
track: server
untested: false
unverified: false
why: |-
  Django 3.0 is past end of life (2021-04-06). Must happen before step 8: Django 3.0.14 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 3.1 is a stepping stone.
BECAUSE:
  - reason: end of life 2021-04-06
    source: https://endoflife.date/django
    target: "[[Release/django-3.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-3.1]]"
  - reason: Django 3.0 does not support Python 3.12
    source: https://pypi.org/project/django/3.0.14/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/django-3.0]]"
MOVES:
  - from: django-3.0
    lockstep: false
    target: "[[Release/django-3.1]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-4]]"
---

Why now:
- Django 3.0 is past end of life (2021-04-06).
- Must happen before step 8: Django 3.0.14 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 3.1 is a stepping stone.

Declared compatible:
- Django 3.1.14 supports PostgreSQL 12 (django-docs).
- Django 3.1.14 supports Python 3.8 (classifier).
