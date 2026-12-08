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
n: 7
name: dashboard-2022-plan-7
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 5.0 → 5.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Django 5.0 is past end of life (2025-04-02). Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone. Breaking release: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField. The packages declare it compatible, but your code may have to change; test this step.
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
FROM:
  - "[[Release/django-5.0]]"
MOVES:
  - from: django-5.0
    lockstep: false
    target: "[[Release/django-5.1]]"
THEN:
  - "[[Step/dashboard-2022-plan-8]]"
---

Pin:
- django==5.1.15

Why now:
- Django 5.0 is past end of life (2025-04-02).
- Django's docs recommend upgrading one feature release at a time, so Django 5.1 is a stepping stone.
- Breaking release: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 5.1.15 supports PostgreSQL 14 (django-docs).
- Django 5.1.15 supports Python 3.10 (classifier).
- Django REST framework 3.16.1 supports Django 5.1 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
