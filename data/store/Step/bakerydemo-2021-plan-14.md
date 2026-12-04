---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==4.1.13
lockstep: false
major: []
n: 14
name: bakerydemo-2021-plan-14
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.1 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 4.0 → 4.1"
track: server
unchecked_pins:
  - django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
  - django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Django 4.0 is past end of life (2023-04-01). Must happen before step 15: django-storages 1.14.6 does not support Django 4.0 (declares Django 3.2, 4.1, 4.2, 5.0, 5.1; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone.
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
  - "[[Step/bakerydemo-2021-plan-15]]"
---

Pin:
- django==4.1.13

Why now:
- Django 4.0 is past end of life (2023-04-01).
- Must happen before step 15: django-storages 1.14.6 does not support Django 4.0 (declares Django 3.2, 4.1, 4.2, 5.0, 5.1; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone.

Declared compatible:
- Django 4.1.13 supports PostgreSQL 16 (django-docs).
- Django 4.1.13 supports Python 3.10 (classifier).
- django-storages 1.13.2 supports Django 4.1 (classifier).
- Wagtail 4.0.4 supports Django 4.1 (classifier).
- WhiteNoise 6.7.0 supports Django 4.1 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.1 is newer than it says

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
