---
type: Step
action: upgrade
breaking:
  - |-
    django-5.1: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField (https://docs.djangoproject.com/en/5.1/releases/5.1/#features-removed-in-5-1)
bumps: []
edits:
  - django==5.1.15
lockstep: false
major: []
n: 31
name: bakerydemo-2021-plan-31
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 5.1 is newer than it says
  - |-
    wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 5.1, a breaking release: that says nothing about 5.1
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 5.0 → 5.1"
track: server
unchecked_pins:
  - django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
  - django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Django 5.0 is past end of life (2025-04-02). Must happen before step 37: Wagtail 7.3.4 does not support Django 5.0 (declares Django 4.2, 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone. Breaking release: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2025-04-02
    source: https://endoflife.date/django
    target: "[[Release/django-5.0]]"
  - reason: |-
      breaking release: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField
    source: https://docs.djangoproject.com/en/5.1/releases/5.1/#features-removed-in-5-1
    target: "[[Release/django-5.1]]"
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
  - "[[Step/bakerydemo-2021-plan-32]]"
---

Pin:
- django==5.1.15

Why now:
- Django 5.0 is past end of life (2025-04-02).
- Must happen before step 37: Wagtail 7.3.4 does not support Django 5.0 (declares Django 4.2, 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone.
- Breaking release: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 5.1.15 supports PostgreSQL 16 (django-docs).
- Django 5.1.15 supports Python 3.12 (classifier).
- django-storages 1.14.6 supports Django 5.1 (classifier).
- Wagtail 6.3.8 supports Django 5.1 (classifier).
- WhiteNoise 6.12.0 supports Django 5.1 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 5.1 is newer than it says
- wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 5.1, a breaking release: that says nothing about 5.1

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
