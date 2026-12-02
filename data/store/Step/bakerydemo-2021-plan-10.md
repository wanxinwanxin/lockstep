---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 10
name: bakerydemo-2021-plan-10
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: PostgreSQL 9.6 → 16"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  PostgreSQL 9.6 is past end of life (2021-11-11). Must happen before step 13: Django 4.0.10 does not support PostgreSQL 9.6 (declares PostgreSQL 10 and higher; evidence: django-docs).
BECAUSE:
  - reason: Django 4.0 does not support PostgreSQL 9.6
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/django-4.0]]"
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
  - "[[Step/bakerydemo-2021-plan-11]]"
---

Why now:
- PostgreSQL 9.6 is past end of life (2021-11-11).
- Must happen before step 13: Django 4.0.10 does not support PostgreSQL 9.6 (declares PostgreSQL 10 and higher; evidence: django-docs).

Declared compatible:
- Django 3.2.25 supports PostgreSQL 16 (django-docs).

Resolver:
- uv resolves this step's whole pin set
