---
type: Step
action: upgrade
lockstep: false
n: 3
name: django-on-docker-2020-plan-3
status: todo
summary: "Upgrade: PostgreSQL 12 → 16"
track: server
untested: false
why: |-
  PostgreSQL 12 is past end of life (2024-11-21). Must happen before step 7: Django 5.2.19 does not support PostgreSQL 12 (declares PostgreSQL 14 and higher; evidence: django-docs).
BECAUSE:
  - reason: Django 5.2 does not support PostgreSQL 12
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/django-5.2]]"
  - reason: end of life 2024-11-21
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-12]]"
FROM:
  - "[[Release/postgresql-12]]"
MOVES:
  - from: postgresql-12
    lockstep: false
    target: "[[Release/postgresql-16]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-4]]"
---

Why now:
- PostgreSQL 12 is past end of life (2024-11-21).
- Must happen before step 7: Django 5.2.19 does not support PostgreSQL 12 (declares PostgreSQL 14 and higher; evidence: django-docs).

Safe because:
- Django 3.0.14 supports PostgreSQL 16 (django-docs).
