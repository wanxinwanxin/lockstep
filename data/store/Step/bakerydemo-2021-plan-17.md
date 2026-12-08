---
type: Step
action: upgrade
breaking:
  - |-
    django-4.1: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument (https://docs.djangoproject.com/en/4.1/releases/4.1/#features-removed-in-4-1)
bumps: []
edits:
  - django==4.1.13
lockstep: false
major: []
n: 17
name: bakerydemo-2021-plan-17
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.1 is newer than it says
  - |-
    wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 4.1, a breaking release: that says nothing about 4.1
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
  Django 4.0 is past end of life (2023-04-01). Must happen before step 18: django-storages 1.14.6 does not support Django 4.0 (declares Django 3.2, 4.1, 4.2, 5.0, 5.1; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone. Breaking release: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2023-04-01
    source: https://endoflife.date/django
    target: "[[Release/django-4.0]]"
  - reason: |-
      breaking release: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument
    source: https://docs.djangoproject.com/en/4.1/releases/4.1/#features-removed-in-4-1
    target: "[[Release/django-4.1]]"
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
  - "[[Step/bakerydemo-2021-plan-18]]"
---

Pin:
- django==4.1.13

Why now:
- Django 4.0 is past end of life (2023-04-01).
- Must happen before step 18: django-storages 1.14.6 does not support Django 4.0 (declares Django 3.2, 4.1, 4.2, 5.0, 5.1; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone.
- Breaking release: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 4.1.13 supports PostgreSQL 11 (django-docs).
- Django 4.1.13 supports Python 3.8 (classifier).
- django-storages 1.13.2 supports Django 4.1 (classifier).
- Wagtail 4.2.4 supports Django 4.1 (classifier).
- WhiteNoise 6.7.0 supports Django 4.1 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.1 is newer than it says
- wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 4.1, a breaking release: that says nothing about 4.1

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
