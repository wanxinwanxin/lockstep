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
n: 12
name: bakerydemo-2021-plan-12
outside_test:
  - |-
    django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.0 is newer than it says
  - |-
    wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 4.0, a breaking release: that says nothing about 4.0
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 3.2 → 4.0"
track: server
unchecked_pins:
  - django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
  - django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Django 3.2 is past end of life (2024-04-01). Must happen before step 20: WhiteNoise 6.12.0 does not support Django 3.2 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier). Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone. Breaking release: Django 4.0 removed the APIs deprecated in 3.0 and 3.1, such as django.conf.urls.url() and ugettext(). The packages declare it compatible, but your code may have to change; test this step.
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
  - reason: WhiteNoise 6.12 does not support Django 3.2
    source: https://pypi.org/project/whitenoise/6.12.0/
    target: "[[Release/whitenoise-6.12]]"
FROM:
  - "[[Release/django-3.2]]"
MOVES:
  - from: django-3.2
    lockstep: false
    target: "[[Release/django-4.0]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-13]]"
---

Pin:
- django==4.0.10

Why now:
- Django 3.2 is past end of life (2024-04-01).
- Must happen before step 20: WhiteNoise 6.12.0 does not support Django 3.2 (declares Django 4.2, 5.0, 5.1, 5.2, 6.0; evidence: classifier).
- Django's docs recommend upgrading one feature release at a time, so Django 4.0 is a stepping stone.
- Breaking release: Django 4.0 removed the APIs deprecated in 3.0 and 3.1, such as django.conf.urls.url() and ugettext(). The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 4.0.10 supports PostgreSQL 16 (django-docs).
- Django 4.0.10 supports Python 3.10 (classifier).
- django-storages 1.13.2 supports Django 4.0 (classifier).
- Wagtail 4.0.4 supports Django 4.0 (classifier).
- WhiteNoise 6.0.0 supports Django 4.0 (classifier).

Test (pins outside the graph, or set aside):
- django-redis 4.11.0 declares Django 1.11, 2.2, 3.0 (classifier): 4.0 is newer than it says
- wagtailfontawesome 1.1.4 declares Django >=1.7.1, and came out in 2019-02, before Django 4.0, a breaking release: that says nothing about 4.0

Not checked (pins outside the graph):
- django-cache-url 2.0.0 is a Django package that doesn't say which versions it supports
- django-dotenv 1.4.1 is a Django package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
