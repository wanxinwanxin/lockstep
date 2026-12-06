---
type: Step
action: upgrade
breaking:
  - |-
    django-5.0: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True (https://docs.djangoproject.com/en/5.0/releases/5.0/#features-removed-in-5-0)
bumps: []
edits:
  - django==5.0.14
lockstep: false
major: []
n: 29
name: bakerydemo-2021-plan-29
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 5.0 is newer than it says
  - |-
    wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 5.0, a breaking release: that says nothing about 5.0
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 4.2 → 5.0"
track: server
unchecked_pins:
  - django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
  - django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Django 4.2 is past end of life (2026-04-07). Must happen before step 38: Wagtail 7.4.4 does not support Django 4.2 (declares Django 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone. Breaking release: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2026-04-07
    source: https://endoflife.date/django
    target: "[[Release/django-4.2]]"
  - reason: |-
      breaking release: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True
    source: https://docs.djangoproject.com/en/5.0/releases/5.0/#features-removed-in-5-0
    target: "[[Release/django-5.0]]"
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
  - "[[Step/bakerydemo-2021-plan-30]]"
---

Pin:
- django==5.0.14

Why now:
- Django 4.2 is past end of life (2026-04-07).
- Must happen before step 38: Wagtail 7.4.4 does not support Django 4.2 (declares Django 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone.
- Breaking release: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 5.0.14 supports PostgreSQL 16 (django-docs).
- Django 5.0.14 supports Python 3.12 (classifier).
- django-storages 1.14.6 supports Django 5.0 (classifier).
- Wagtail 6.2.4 supports Django 5.0 (classifier).
- WhiteNoise 6.12.0 supports Django 5.0 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 5.0 is newer than it says
- wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 5.0, a breaking release: that says nothing about 5.0

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
