---
type: Step
action: upgrade
breaking:
  - |-
    django-3.1: Django 3.1 removed the APIs deprecated in 2.2, such as django.utils.timezone.FixedOffset, QuerySetPaginator, the FILE_CHARSET setting and CachedStaticFilesStorage (https://docs.djangoproject.com/en/3.1/releases/3.1/#features-removed-in-3-1)
bumps: []
edits:
  - django==3.1.14
lockstep: false
major: []
n: 2
name: django-on-docker-2020-plan-2
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django 3.0 → 3.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Django 3.0 is past end of life (2021-04-06). Must happen before step 3: Django 3.0.14 does not support psycopg2-binary 2.9.10 (declares psycopg2-binary 2.7.4–2.8.6 (psycopg2 2.9 breaks Django's UTC check; Django 3.1 is the first release for psycopg2-binary 2.9); evidence: issue-tracker). Django's docs recommend upgrading one feature release at a time, so Django 3.1 is a stepping stone. Breaking release: Django 3.1 removed the APIs deprecated in 2.2, such as django.utils.timezone.FixedOffset, QuerySetPaginator, the FILE_CHARSET setting and CachedStaticFilesStorage. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2021-04-06
    source: https://endoflife.date/django
    target: "[[Release/django-3.0]]"
  - reason: |-
      breaking release: Django 3.1 removed the APIs deprecated in 2.2, such as django.utils.timezone.FixedOffset, QuerySetPaginator, the FILE_CHARSET setting and CachedStaticFilesStorage
    source: https://docs.djangoproject.com/en/3.1/releases/3.1/#features-removed-in-3-1
    target: "[[Release/django-3.1]]"
  - reason: stepping stone on the documented upgrade path
    source: https://docs.djangoproject.com/en/5.2/howto/upgrade-version/
    target: "[[Release/django-3.1]]"
  - reason: Django 3.0 does not support psycopg2-binary 2.9.10
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-binary-2.9.10]]"
FROM:
  - "[[Release/django-3.0]]"
MOVES:
  - from: django-3.0
    lockstep: false
    target: "[[Release/django-3.1]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-3]]"
---

Pin:
- django==3.1.14

Why now:
- Django 3.0 is past end of life (2021-04-06).
- Must happen before step 3: Django 3.0.14 does not support psycopg2-binary 2.9.10 (declares psycopg2-binary 2.7.4–2.8.6 (psycopg2 2.9 breaks Django's UTC check; Django 3.1 is the first release for psycopg2-binary 2.9); evidence: issue-tracker).
- Django's docs recommend upgrading one feature release at a time, so Django 3.1 is a stepping stone.
- Breaking release: Django 3.1 removed the APIs deprecated in 2.2, such as django.utils.timezone.FixedOffset, QuerySetPaginator, the FILE_CHARSET setting and CachedStaticFilesStorage. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 3.1.14 supports PostgreSQL 12 (django-docs).
- Django 3.1.14 supports Python 3.8 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
