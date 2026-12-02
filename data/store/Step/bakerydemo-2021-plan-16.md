---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 16
name: bakerydemo-2021-plan-16
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: django-storages 1.13 → 1.14"
track: server
unchecked_pins: []
untested: false
unverified: false
why: Keeps the later steps compatible.
FROM:
  - "[[Release/django-storages-1.13]]"
MOVES:
  - from: django-storages-1.13
    lockstep: false
    target: "[[Release/django-storages-1.14]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-17]]"
---

Why now:
- Keeps the later steps compatible.

Declared compatible:
- django-storages 1.14.6 supports Django 4.1 (classifier).
- django-storages 1.14.6 supports Python 3.10 (classifier).

Resolver:
- uv resolves this step's whole pin set
