---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - django==5.2.19
lockstep: false
major: []
n: 31
name: bakerydemo-2021-plan-31
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 5.2 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 5.1 → 5.2"
track: server
unchecked_pins:
  - django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
  - django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports
untested: true
unverified: false
why: |-
  Django 5.1 is past end of life (2025-12-03). Must happen before step 34: Wagtail 7.3.4 does not support Django 5.1 (declares Django 4.2, 5.2, 6.0; evidence: classifier). Test this step: django-storages 1.14.6 does not declare Django 5.2 (it declares Django 3.2, 4.1, 4.2, 5.0, 5.1), but its requirements allow it. No declared plan reaches the goal.
BECAUSE:
  - reason: end of life 2025-12-03
    source: https://endoflife.date/django
    target: "[[Release/django-5.1]]"
  - reason: django-storages 1.14 does not declare Django 5.2; untested
    source: https://pypi.org/project/django-storages/1.14.6/
    target: "[[Release/django-5.2]]"
  - reason: Wagtail 7.3 does not support Django 5.1
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/wagtail-7.3]]"
FROM:
  - "[[Release/django-5.1]]"
MOVES:
  - from: django-5.1
    lockstep: false
    target: "[[Release/django-5.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-32]]"
---

Pin:
- django==5.2.19

Why now:
- Django 5.1 is past end of life (2025-12-03).
- Must happen before step 34: Wagtail 7.3.4 does not support Django 5.1 (declares Django 4.2, 5.2, 6.0; evidence: classifier).
- Test this step: django-storages 1.14.6 does not declare Django 5.2 (it declares Django 3.2, 4.1, 4.2, 5.0, 5.1), but its requirements allow it. No declared plan reaches the goal.

Declared compatible:
- Django 5.2.19 supports PostgreSQL 16 (django-docs).
- Django 5.2.19 supports Python 3.10 (classifier).
- django-storages 1.14.6 with Django 5.2: not declared, but allowed by its requirements (test it).
- Wagtail 7.0.10 supports Django 5.2 (classifier).
- WhiteNoise 6.12.0 supports Django 5.2 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 5.2 is newer than it says

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
