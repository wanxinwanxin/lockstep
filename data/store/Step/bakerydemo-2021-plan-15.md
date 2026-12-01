---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 15
name: bakerydemo-2021-plan-15
status: todo
summary: "Upgrade: Django 4.0 → 4.1"
track: server
untested: false
unverified: false
why: |-
  Django 4.0 is past end of life (2023-04-01). Must happen before step 16: django-storages 1.14.6 does not support Django 4.0 (declares Django 3.2, 4.1, 4.2, 5.0, 5.1; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone.
BECAUSE:
  - reason: end of life 2023-04-01
    source: https://endoflife.date/django
    target: "[[Release/django-4.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-4.1]]"
  - reason: django-storages 1.14 does not support Django 4.0
    source: https://pypi.org/project/django-storages/1.14.6/
    target: "[[Release/django-storages-1.14]]"
FROM:
  - "[[Release/django-4.0]]"
MOVES:
  - from: django-4.0
    lockstep: false
    target: "[[Release/django-4.1]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-16]]"
---

Why now:
- Django 4.0 is past end of life (2023-04-01).
- Must happen before step 16: django-storages 1.14.6 does not support Django 4.0 (declares Django 3.2, 4.1, 4.2, 5.0, 5.1; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone.

Declared compatible:
- Django 4.1.13 supports PostgreSQL 16 (django-docs).
- Django 4.1.13 supports Python 3.10 (classifier).
- django-storages 1.13.2 supports Django 4.1 (classifier).
- Wagtail 4.0.4 supports Django 4.1 (classifier).
- WhiteNoise 6.7.0 supports Django 4.1 (classifier).
