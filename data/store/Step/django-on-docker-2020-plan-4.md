---
type: Step
action: upgrade
lockstep: false
n: 4
name: django-on-docker-2020-plan-4
status: todo
summary: "Upgrade: Django 3.0 → 3.2"
track: server
untested: false
why: |-
  Django 3.0 is past end of life (2021-04-06). Must happen before step 6: Django 3.0.14 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Django upgrades go one LTS at a time, so Django 3.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2021-04-06
    source: https://endoflife.date/django
    target: "[[Release/django-3.0]]"
  - reason: Django 3.0 does not support Python 3.12
    source: https://pypi.org/project/django/3.0.14/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/django-3.0]]"
MOVES:
  - from: django-3.0
    lockstep: false
    target: "[[Release/django-3.2]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-5]]"
---

Why now:
- Django 3.0 is past end of life (2021-04-06).
- Must happen before step 6: Django 3.0.14 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Django upgrades go one LTS at a time, so Django 3.2 is a stepping stone.

Safe because:
- Django 3.2.25 supports PostgreSQL 16 (django-docs).
- Django 3.2.25 supports Python 3.8 (classifier).
