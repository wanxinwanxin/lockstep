---
type: Step
action: os-upgrade
lockstep: false
n: 14
name: priya-shop-plan-14
status: todo
summary: |-
  Upgrade the OS: Ubuntu 22.04 → 24.04, PostgreSQL 14 → 16, Python 3.10 → 3.12
track: server
untested: false
why: Ubuntu 22.04 reaches end of life on 2027-06-01, before your goal date 2027-12-01. PostgreSQL 14 reaches end of life on 2027-06-01, before your goal date 2027-12-01. Python 3.10 reaches end of life on 2027-06-01, before your goal date 2027-12-01.
BECAUSE:
  - reason: end of life 2027-06-01
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-14]]"
  - reason: end of life 2027-06-01
    source: https://endoflife.date/python
    target: "[[Release/python-3.10]]"
  - reason: end of life 2027-06-01
    source: https://endoflife.date/ubuntu
    target: "[[Release/ubuntu-22.04]]"
FROM:
  - "[[Release/postgresql-14]]"
  - "[[Release/python-3.10]]"
  - "[[Release/ubuntu-22.04]]"
MOVES:
  - from: postgresql-14
    lockstep: false
    target: "[[Release/postgresql-16]]"
  - from: python-3.10
    lockstep: false
    target: "[[Release/python-3.12]]"
  - from: ubuntu-22.04
    lockstep: false
    target: "[[Release/ubuntu-24.04]]"
THEN:
  - "[[Step/priya-shop-plan-15]]"
---

Why now:
- Ubuntu 22.04 reaches end of life on 2027-06-01, before your goal date 2027-12-01.
- PostgreSQL 14 reaches end of life on 2027-06-01, before your goal date 2027-12-01.
- Python 3.10 reaches end of life on 2027-06-01, before your goal date 2027-12-01.

Safe because:
- Ubuntu 24.04 ships PostgreSQL 16 (postgresql-16 16.2-1ubuntu4).
- Ubuntu 24.04 ships Python 3.12 (python3-defaults 3.12.3-0ubuntu1).
- Django 5.2.19 supports PostgreSQL 16 (django-docs).
- Celery 5.5.3 supports Python 3.12 (classifier).
- Django 5.2.19 supports Python 3.12 (classifier).
- Django REST framework 3.17.2 supports Python 3.12 (classifier).
- Gunicorn 23.0.0 supports Python 3.12 (classifier).
- Pillow 10.4.0 supports Python 3.12 (wheel).
- psycopg2-binary 2.9.10 supports Python 3.12 (wheel).
