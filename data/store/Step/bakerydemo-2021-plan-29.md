---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 29
name: bakerydemo-2021-plan-29
status: todo
summary: "Upgrade: Django 5.0 → 5.1"
track: server
untested: false
unverified: false
why: |-
  Django 5.0 is past end of life (2025-04-02). Must happen before step 35: Wagtail 7.3.4 does not support Django 5.0 (declares Django 4.2, 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone.
BECAUSE:
  - reason: end of life 2025-04-02
    source: https://endoflife.date/django
    target: "[[Release/django-5.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-5.1]]"
  - reason: Wagtail 7.3 does not support Django 5.0
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/wagtail-7.3]]"
FROM:
  - "[[Release/django-5.0]]"
MOVES:
  - from: django-5.0
    lockstep: false
    target: "[[Release/django-5.1]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-30]]"
---

Why now:
- Django 5.0 is past end of life (2025-04-02).
- Must happen before step 35: Wagtail 7.3.4 does not support Django 5.0 (declares Django 4.2, 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone.

Declared compatible:
- Django 5.1.15 supports PostgreSQL 16 (django-docs).
- Django 5.1.15 supports Python 3.10 (classifier).
- django-storages 1.14.6 supports Django 5.1 (classifier).
- Wagtail 6.3.8 supports Django 5.1 (classifier).
- WhiteNoise 6.12.0 supports Django 5.1 (classifier).
