---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 5
name: django-on-docker-2020-plan-5
status: todo
summary: "Upgrade: Django 3.2 → 4.0"
track: server
untested: false
unverified: false
why: |-
  Django 3.2 is past end of life (2024-04-01). Must happen before step 8: Django 3.2.25 does not support Python 3.12 (declares Python 3.6–3.10; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone.
BECAUSE:
  - reason: end of life 2024-04-01
    source: https://endoflife.date/django
    target: "[[Release/django-3.2]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-4.0]]"
  - reason: Django 3.2 does not support Python 3.12
    source: https://pypi.org/project/django/3.2.25/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/django-3.2]]"
MOVES:
  - from: django-3.2
    lockstep: false
    target: "[[Release/django-4.0]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-6]]"
---

Why now:
- Django 3.2 is past end of life (2024-04-01).
- Must happen before step 8: Django 3.2.25 does not support Python 3.12 (declares Python 3.6–3.10; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone.

Declared compatible:
- Django 4.0.10 supports PostgreSQL 12 (django-docs).
- Django 4.0.10 supports Python 3.8 (classifier).
