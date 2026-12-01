---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 20
name: bakerydemo-2021-plan-20
status: todo
summary: "Upgrade: Django 4.1 → 4.2"
track: server
untested: false
unverified: false
why: |-
  Django 4.1 is past end of life (2023-12-01). Must happen before step 21: WhiteNoise 6.12.0 does not support Django 4.1 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2023-12-01
    source: https://endoflife.date/django
    target: "[[Release/django-4.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-4.2]]"
  - reason: WhiteNoise 6.12 does not support Django 4.1
    source: https://pypi.org/project/whitenoise/6.12.0/
    target: "[[Release/whitenoise-6.12]]"
FROM:
  - "[[Release/django-4.1]]"
MOVES:
  - from: django-4.1
    lockstep: false
    target: "[[Release/django-4.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-21]]"
---

Why now:
- Django 4.1 is past end of life (2023-12-01).
- Must happen before step 21: WhiteNoise 6.12.0 does not support Django 4.1 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.

Declared compatible:
- Django 4.2.30 supports PostgreSQL 16 (django-docs).
- Django 4.2.30 supports Python 3.10 (classifier).
- django-storages 1.14.6 supports Django 4.2 (classifier).
- Wagtail 5.0.5 supports Django 4.2 (classifier).
- WhiteNoise 6.7.0 supports Django 4.2 (classifier).
