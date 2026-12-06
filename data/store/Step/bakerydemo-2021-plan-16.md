---
type: Step
action: upgrade
breaking: []
bumps: []
edits: []
lockstep: false
major: []
n: 16
name: bakerydemo-2021-plan-16
outside_test: []
resolver: skipped
resolver_detail: "not run: this step changes no Python package, so uv has nothing new to resolve"
status: todo
summary: "Upgrade: PostgreSQL 10 → 11"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  PostgreSQL 10 is past end of life (2022-11-10). Must happen before step 17: Django 4.1.13 does not support PostgreSQL 10 (declares PostgreSQL 11 and higher; evidence: django-docs). Why not PostgreSQL 16 now: Django 4.0.10, which the stack runs at step 16, doesn't declare it (PostgreSQL 10 and higher, written when PostgreSQL 15 was the newest; evidence: django-docs). Each Django release's docs name the PostgreSQL versions it supports, so the database moves up with Django instead of jumping to PostgreSQL 16 under Django releases that never declared it.
BECAUSE:
  - reason: Django 4.0 does not declare PostgreSQL 16
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/django-4.0]]"
  - reason: Django 4.1 does not support PostgreSQL 10
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/django-4.1]]"
  - reason: end of life 2022-11-10
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-10]]"
FROM:
  - "[[Release/postgresql-10]]"
MOVES:
  - from: postgresql-10
    lockstep: false
    target: "[[Release/postgresql-11]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-17]]"
---

Why now:
- PostgreSQL 10 is past end of life (2022-11-10).
- Must happen before step 17: Django 4.1.13 does not support PostgreSQL 10 (declares PostgreSQL 11 and higher; evidence: django-docs).
- Why not PostgreSQL 16 now: Django 4.0.10, which the stack runs at step 16, doesn't declare it (PostgreSQL 10 and higher, written when PostgreSQL 15 was the newest; evidence: django-docs). Each Django release's docs name the PostgreSQL versions it supports, so the database moves up with Django instead of jumping to PostgreSQL 16 under Django releases that never declared it.

Declared compatible:
- Django 4.0.10 supports PostgreSQL 11 (django-docs).

Resolver:
- not run: this step changes no Python package, so uv has nothing new to resolve
