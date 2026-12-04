---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==4.2.30
lockstep: false
major: []
n: 19
name: bakerydemo-2021-plan-19
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.2 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 4.1 → 4.2"
track: server
unchecked_pins:
  - django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
  - django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Django 4.1 is past end of life (2023-12-01). Must happen before step 20: WhiteNoise 6.12.0 does not support Django 4.1 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.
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
  - "[[Step/bakerydemo-2021-plan-20]]"
---

Pin:
- django==4.2.30

Why now:
- Django 4.1 is past end of life (2023-12-01).
- Must happen before step 20: WhiteNoise 6.12.0 does not support Django 4.1 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.2 is a stepping stone.

Declared compatible:
- Django 4.2.30 supports PostgreSQL 16 (django-docs).
- Django 4.2.30 supports Python 3.10 (classifier).
- django-storages 1.14.6 supports Django 4.2 (classifier).
- Wagtail 5.0.5 supports Django 4.2 (classifier).
- WhiteNoise 6.7.0 supports Django 4.2 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.2 is newer than it says

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
