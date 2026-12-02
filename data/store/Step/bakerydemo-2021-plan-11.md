---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 11
name: bakerydemo-2021-plan-11
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: django-storages 1.12 → 1.13"
track: server
unchecked_pins: []
untested: false
unverified: false
why: Keeps the later steps compatible.
FROM:
  - "[[Release/django-storages-1.12]]"
MOVES:
  - from: django-storages-1.12
    lockstep: false
    target: "[[Release/django-storages-1.13]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-12]]"
---

Why now:
- Keeps the later steps compatible.

Declared compatible:
- django-storages 1.13.2 supports Django 3.2 (classifier).
- django-storages 1.13.2 supports Python 3.7 (classifier).

Resolver:
- uv resolves this step's whole pin set
