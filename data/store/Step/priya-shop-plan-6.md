---
type: Step
action: os-upgrade
breaking:
  - |-
    python-3.10: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import (https://docs.python.org/3/whatsnew/3.10.html#removed)
bumps: []
edits: []
lockstep: false
major: []
n: 6
name: priya-shop-plan-6
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade the OS: Ubuntu 20.04 → 22.04, PostgreSQL 12 → 14, Python 3.8 → 3.10
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Ubuntu 20.04 is past end of life (2025-05-31). Ubuntu upgrades go one LTS at a time, so Ubuntu 22.04 is a stepping stone. PostgreSQL 12 is past end of life (2025-05-31). Must happen before step 9: Django 5.1.15 does not support PostgreSQL 12 (declares PostgreSQL 13 and higher; evidence: django-docs). Python 3.8 is past end of life (2025-05-31). Must happen before step 7: Django REST framework 3.17.2 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier). Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Django 5.1 does not support PostgreSQL 12
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/django-5.1]]"
  - reason: Django REST framework 3.17 does not support Python 3.8
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/djangorestframework-3.17]]"
  - reason: end of life 2025-05-31
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-12]]"
  - reason: |-
      breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import
    source: https://docs.python.org/3/whatsnew/3.10.html#removed
    target: "[[Release/python-3.10]]"
  - reason: end of life 2025-05-31
    source: https://endoflife.date/python
    target: "[[Release/python-3.8]]"
  - reason: end of life 2025-05-31
    source: https://endoflife.date/ubuntu
    target: "[[Release/ubuntu-20.04]]"
  - reason: stepping stone on the documented upgrade path
    source: https://ubuntu.com/server/docs/how-to-upgrade-your-release
    target: "[[Release/ubuntu-22.04]]"
FROM:
  - "[[Release/postgresql-12]]"
  - "[[Release/python-3.8]]"
  - "[[Release/ubuntu-20.04]]"
MOVES:
  - from: postgresql-12
    lockstep: false
    target: "[[Release/postgresql-14]]"
  - from: python-3.8
    lockstep: false
    target: "[[Release/python-3.10]]"
  - from: ubuntu-20.04
    lockstep: false
    target: "[[Release/ubuntu-22.04]]"
THEN:
  - "[[Step/priya-shop-plan-7]]"
---

Why now:
- Ubuntu 20.04 is past end of life (2025-05-31).
- Ubuntu upgrades go one LTS at a time, so Ubuntu 22.04 is a stepping stone.
- PostgreSQL 12 is past end of life (2025-05-31).
- Must happen before step 9: Django 5.1.15 does not support PostgreSQL 12 (declares PostgreSQL 13 and higher; evidence: django-docs).
- Python 3.8 is past end of life (2025-05-31).
- Must happen before step 7: Django REST framework 3.17.2 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier).
- Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Ubuntu 22.04 ships PostgreSQL 14 (postgresql-14 14.2-1ubuntu1).
- Ubuntu 22.04 ships Python 3.10 (python3-defaults 3.10.4-0ubuntu2).
- Django 4.2.30 supports PostgreSQL 14 (django-docs).
- Celery 5.5.3 supports Python 3.10 (classifier).
- Django 4.2.30 supports Python 3.10 (classifier).
- Django REST framework 3.15.1 supports Python 3.10 (classifier).
- Gunicorn 23.0.0 supports Python 3.10 (classifier).
- Pillow 10.4.0 supports Python 3.10 (wheel).
- psycopg2-binary 2.9.10 supports Python 3.10 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
