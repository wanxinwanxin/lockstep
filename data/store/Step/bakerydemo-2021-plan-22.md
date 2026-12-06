---
type: Step
action: upgrade
breaking: []
bumps: []
edits: []
lockstep: false
major: []
n: 22
name: bakerydemo-2021-plan-22
outside_test: []
resolver: skipped
resolver_detail: "not run: this step changes no Python package, so uv has nothing new to resolve"
status: todo
summary: "Upgrade: PostgreSQL 11 → 16"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  PostgreSQL 11 is past end of life (2023-11-09). Must happen before step 23: Django 4.2.30 does not support PostgreSQL 11 (declares PostgreSQL 12 and higher; evidence: django-docs).
BECAUSE:
  - reason: Django 4.2 does not support PostgreSQL 11
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/django-4.2]]"
  - reason: end of life 2023-11-09
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-11]]"
FROM:
  - "[[Release/postgresql-11]]"
MOVES:
  - from: postgresql-11
    lockstep: false
    target: "[[Release/postgresql-16]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-23]]"
---

Why now:
- PostgreSQL 11 is past end of life (2023-11-09).
- Must happen before step 23: Django 4.2.30 does not support PostgreSQL 11 (declares PostgreSQL 12 and higher; evidence: django-docs).

Declared compatible:
- Django 4.1.13 supports PostgreSQL 16 (django-docs).

Resolver:
- not run: this step changes no Python package, so uv has nothing new to resolve
