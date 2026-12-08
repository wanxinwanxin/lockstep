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
n: 3
name: dashboard-2022-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 4.0 → 4.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Django 4.0 is past end of life (2023-04-01). Must happen before step 5: Django REST framework 3.16.1 does not support Django 4.0 (declares Django 4.2, 5.0, 5.1, 5.2; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone. Breaking release: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument. The packages declare it compatible, but your code may have to change; test this step.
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
  - reason: Django REST framework 3.16 does not support Django 4.0
    source: https://pypi.org/project/djangorestframework/3.16.1/
    target: "[[Release/djangorestframework-3.16]]"
FROM:
  - "[[Release/django-4.0]]"
MOVES:
  - from: django-4.0
    lockstep: false
    target: "[[Release/django-4.1]]"
THEN:
  - "[[Step/dashboard-2022-plan-4]]"
---

Pin:
- django==4.1.13

Why now:
- Django 4.0 is past end of life (2023-04-01).
- Must happen before step 5: Django REST framework 3.16.1 does not support Django 4.0 (declares Django 4.2, 5.0, 5.1, 5.2; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.1 is a stepping stone.
- Breaking release: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 4.1.13 supports PostgreSQL 14 (django-docs).
- Django 4.1.13 supports Python 3.10 (classifier).
- Django REST framework 3.15.1 supports Django 4.1 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
