---
type: Step
action: upgrade
breaking:
  - |-
    django-4.0: Django 4.0 removed the APIs deprecated in 3.0 and 3.1, such as django.conf.urls.url() and ugettext() (https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0)
bumps: []
edits:
  - django==4.0.10
lockstep: false
major: []
n: 3
name: priya-shop-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 3.2 → 4.0"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Django 3.2 is past end of life (2024-04-01). Must happen before step 7: Django REST framework 3.17.2 does not support Django 3.2 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone. Breaking release: Django 4.0 removed the APIs deprecated in 3.0 and 3.1, such as django.conf.urls.url() and ugettext(). The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2024-04-01
    source: https://endoflife.date/django
    target: "[[Release/django-3.2]]"
  - reason: |-
      breaking release: Django 4.0 removed the APIs deprecated in 3.0 and 3.1, such as django.conf.urls.url() and ugettext()
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-4.0]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-4.0]]"
  - reason: Django REST framework 3.17 does not support Django 3.2
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/djangorestframework-3.17]]"
FROM:
  - "[[Release/django-3.2]]"
MOVES:
  - from: django-3.2
    lockstep: false
    target: "[[Release/django-4.0]]"
THEN:
  - "[[Step/priya-shop-plan-4]]"
---

Pin:
- django==4.0.10

Why now:
- Django 3.2 is past end of life (2024-04-01).
- Must happen before step 7: Django REST framework 3.17.2 does not support Django 3.2 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone.
- Breaking release: Django 4.0 removed the APIs deprecated in 3.0 and 3.1, such as django.conf.urls.url() and ugettext(). The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 4.0.10 supports PostgreSQL 12 (django-docs).
- Django 4.0.10 supports Python 3.8 (classifier).
- Django REST framework 3.15.1 supports Django 4.0 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
