---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==3.2.25
lockstep: false
major: []
n: 5
name: bakerydemo-2021-plan-5
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 3.2 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 3.1 → 3.2"
track: server
unchecked_pins:
  - django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
  - django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Django 3.1 is past end of life (2021-12-07). Must happen before step 6: Wagtail 2.16.3 does not support Django 3.1 (declares Django 3.2, 4.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 3.2 is a stepping stone.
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
  - "[[Step/bakerydemo-2021-plan-6]]"
---

Pin:
- django==3.2.25

Why now:
- Django 3.1 is past end of life (2021-12-07).
- Must happen before step 6: Wagtail 2.16.3 does not support Django 3.1 (declares Django 3.2, 4.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 3.2 is a stepping stone.

Declared compatible:
- Django 3.2.25 supports PostgreSQL 9.6 (django-docs).
- Django 3.2.25 supports Python 3.7 (classifier).
- django-storages 1.12.3 supports Django 3.2 (classifier).
- Wagtail 2.15.6 supports Django 3.2 (classifier).
- WhiteNoise 6.0.0 supports Django 3.2 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 3.2 is newer than it says

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
