---
type: Step
action: os-upgrade
lockstep: true
n: 4
name: priya-shop-plan-4
status: todo
summary: |-
  Upgrade the OS: Ubuntu 20.04 → 22.04, PostgreSQL 12 → 14, Python 3.8 → 3.10 — in lockstep with psycopg2-binary 2.8 → 2.9
track: server
why: |-
  Ubuntu 20.04 is past end of life (2025-05-31). Ubuntu upgrades go one LTS at a time, so Ubuntu 22.04 is a stepping stone. PostgreSQL 12 is past end of life (2025-05-31). Must happen before step 6: Django 5.2.19 does not support PostgreSQL 12 (declares PostgreSQL 14 and higher; evidence: django-docs). Python 3.8 is past end of life (2025-05-31). Must happen before step 5: Django REST framework 3.17.2 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier). Lockstep: psycopg2-binary 2.8.6 does not support Python 3.10 (declares Python 3.6–3.9; wheel); psycopg2-binary 2.9.13 does not support Python 3.8 (declares Python 3.10–3.15; wheel) — so both change in one deploy.
BECAUSE:
  - reason: Django 5.2 does not support PostgreSQL 12
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/django-5.2]]"
  - reason: Django REST framework 3.17 does not support Python 3.8
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/djangorestframework-3.17]]"
  - reason: end of life 2025-05-31
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-12]]"
  - reason: |-
      Lockstep: psycopg2-binary 2.8.6 does not support Python 3.10 (declares Python 3.6–3.9; wheel); psycopg2-binary 2.9.13 does not support Python 3.8 (declares Python 3.10–3.15; wheel) — so both change in one deploy.
    source: ""
    target: "[[Release/psycopg2-binary-2.8]]"
  - reason: end of life 2025-05-31
    source: https://endoflife.date/python
    target: "[[Release/python-3.8]]"
  - reason: end of life 2025-05-31
    source: https://endoflife.date/ubuntu
    target: "[[Release/ubuntu-20.04]]"
FROM:
  - "[[Release/postgresql-12]]"
  - "[[Release/psycopg2-binary-2.8]]"
  - "[[Release/python-3.8]]"
  - "[[Release/ubuntu-20.04]]"
MOVES:
  - from: postgresql-12
    lockstep: false
    target: "[[Release/postgresql-14]]"
  - from: psycopg2-binary-2.8
    lockstep: true
    target: "[[Release/psycopg2-binary-2.9]]"
  - from: python-3.8
    lockstep: false
    target: "[[Release/python-3.10]]"
  - from: ubuntu-20.04
    lockstep: false
    target: "[[Release/ubuntu-22.04]]"
THEN:
  - "[[Step/priya-shop-plan-5]]"
---

Why now:
- Ubuntu 20.04 is past end of life (2025-05-31).
- Ubuntu upgrades go one LTS at a time, so Ubuntu 22.04 is a stepping stone.
- PostgreSQL 12 is past end of life (2025-05-31).
- Must happen before step 6: Django 5.2.19 does not support PostgreSQL 12 (declares PostgreSQL 14 and higher; evidence: django-docs).
- Python 3.8 is past end of life (2025-05-31).
- Must happen before step 5: Django REST framework 3.17.2 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier).
- Lockstep: psycopg2-binary 2.8.6 does not support Python 3.10 (declares Python 3.6–3.9; wheel); psycopg2-binary 2.9.13 does not support Python 3.8 (declares Python 3.10–3.15; wheel) — so both change in one deploy.

Safe because:
- Ubuntu 22.04 ships PostgreSQL 14 (postgresql-14 14.2-1ubuntu1).
- Ubuntu 22.04 ships Python 3.10 (python3-defaults 3.10.4-0ubuntu2).
- Django 3.2.25 supports PostgreSQL 14 (django-docs).
- Celery 5.5.3 supports Python 3.10 (classifier).
- Django 3.2.25 supports Python 3.10 (classifier).
- Django REST framework 3.14.0 supports Python 3.10 (classifier).
- Gunicorn 23.0.0 supports Python 3.10 (classifier).
- Pillow 8.4.0 supports Python 3.10 (wheel).
- psycopg2-binary 2.9.13 supports Python 3.10 (wheel).
