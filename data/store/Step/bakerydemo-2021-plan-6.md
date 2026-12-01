---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 6
name: bakerydemo-2021-plan-6
status: todo
summary: "Upgrade: Django 3.1 → 3.2"
track: server
untested: false
unverified: false
why: |-
  Django 3.1 is past end of life (2021-12-07). Must happen before step 7: Wagtail 2.16.3 does not support Django 3.1 (declares Django 3.2, 4.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 3.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2021-12-07
    source: https://endoflife.date/django
    target: "[[Release/django-3.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-3.2]]"
  - reason: Wagtail 2.16 does not support Django 3.1
    source: https://pypi.org/project/wagtail/2.16.3/
    target: "[[Release/wagtail-2.16]]"
FROM:
  - "[[Release/django-3.1]]"
MOVES:
  - from: django-3.1
    lockstep: false
    target: "[[Release/django-3.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-7]]"
---

Why now:
- Django 3.1 is past end of life (2021-12-07).
- Must happen before step 7: Wagtail 2.16.3 does not support Django 3.1 (declares Django 3.2, 4.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 3.2 is a stepping stone.

Declared compatible:
- Django 3.2.25 supports PostgreSQL 9.6 (django-docs).
- Django 3.2.25 supports Python 3.7 (classifier).
- django-storages 1.12.3 supports Django 3.2 (classifier).
- Wagtail 2.15.6 supports Django 3.2 (classifier).
- WhiteNoise 6.0.0 supports Django 3.2 (classifier).
