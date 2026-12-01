---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 24
name: bakerydemo-2021-plan-24
status: todo
summary: "Upgrade: Django 4.2 → 5.0"
track: server
untested: false
unverified: false
why: |-
  Django 4.2 is past end of life (2026-04-07). Must happen before step 36: Wagtail 7.4.4 does not support Django 4.2 (declares Django 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone.
BECAUSE:
  - reason: end of life 2026-04-07
    source: https://endoflife.date/django
    target: "[[Release/django-4.2]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-5.0]]"
  - reason: Wagtail 7.4 does not support Django 4.2
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/wagtail-7.4]]"
FROM:
  - "[[Release/django-4.2]]"
MOVES:
  - from: django-4.2
    lockstep: false
    target: "[[Release/django-5.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-25]]"
---

Why now:
- Django 4.2 is past end of life (2026-04-07).
- Must happen before step 36: Wagtail 7.4.4 does not support Django 4.2 (declares Django 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone.

Declared compatible:
- Django 5.0.14 supports PostgreSQL 16 (django-docs).
- Django 5.0.14 supports Python 3.10 (classifier).
- django-storages 1.14.6 supports Django 5.0 (classifier).
- Wagtail 5.2.8 supports Django 5.0 (classifier).
- WhiteNoise 6.12.0 supports Django 5.0 (classifier).
