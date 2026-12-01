---
type: Step
action: upgrade
lockstep: false
n: 2
name: bakerydemo-2021-plan-2
status: todo
summary: "Upgrade: PostgreSQL 9.6 → 16"
track: server
untested: false
why: |-
  PostgreSQL 9.6 is past end of life (2021-11-11). Must happen before step 10: Django 4.2.30 does not support PostgreSQL 9.6 (declares PostgreSQL 12 and higher; evidence: django-docs).
BECAUSE:
  - reason: Django 4.2 does not support PostgreSQL 9.6
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/django-4.2]]"
  - reason: end of life 2021-11-11
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-9.6]]"
FROM:
  - "[[Release/postgresql-9.6]]"
MOVES:
  - from: postgresql-9.6
    lockstep: false
    target: "[[Release/postgresql-16]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-3]]"
---

Why now:
- PostgreSQL 9.6 is past end of life (2021-11-11).
- Must happen before step 10: Django 4.2.30 does not support PostgreSQL 9.6 (declares PostgreSQL 12 and higher; evidence: django-docs).

Safe because:
- Django 3.1.14 supports PostgreSQL 16 (django-docs).
