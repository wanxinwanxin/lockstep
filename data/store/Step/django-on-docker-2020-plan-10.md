---
type: Step
action: upgrade
breaking: []
bumps: []
edits: []
lockstep: false
major: []
n: 10
name: django-on-docker-2020-plan-10
outside_test: []
resolver: skipped
resolver_detail: "not run: this step changes no Python package, so uv has nothing new to resolve"
status: todo
summary: "Upgrade: PostgreSQL 12 → 16"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  PostgreSQL 12 is past end of life (2024-11-21). Must happen before step 11: Django 5.1.15 does not support PostgreSQL 12 (declares PostgreSQL 13 and higher; evidence: django-docs).
BECAUSE:
  - reason: Django 5.1 does not support PostgreSQL 12
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/django-5.1]]"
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
  - "[[Step/django-on-docker-2020-plan-11]]"
---

Why now:
- PostgreSQL 12 is past end of life (2024-11-21).
- Must happen before step 11: Django 5.1.15 does not support PostgreSQL 12 (declares PostgreSQL 13 and higher; evidence: django-docs).

Declared compatible:
- Django 5.0.14 supports PostgreSQL 16 (django-docs).

Resolver:
- not run: this step changes no Python package, so uv has nothing new to resolve
