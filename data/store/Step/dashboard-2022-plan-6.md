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
n: 6
name: dashboard-2022-plan-6
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 4.2 → 5.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Django 4.2 is past end of life (2026-04-07). Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone. Breaking release: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True. The packages declare it compatible, but your code may have to change; test this step.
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
FROM:
  - "[[Release/django-4.2]]"
MOVES:
  - from: django-4.2
    lockstep: false
    target: "[[Release/django-5.0]]"
THEN:
  - "[[Step/dashboard-2022-plan-7]]"
---

Pin:
- django==5.0.14

Why now:
- Django 4.2 is past end of life (2026-04-07).
- Django's docs recommend upgrading one feature release at a time, so Django 5.0 is a stepping stone.
- Breaking release: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 5.0.14 supports PostgreSQL 14 (django-docs).
- Django 5.0.14 supports Python 3.10 (classifier).
- Django REST framework 3.16.1 supports Django 5.0 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
