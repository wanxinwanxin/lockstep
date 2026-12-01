---
type: Step
action: upgrade
lockstep: false
n: 3
name: bakerydemo-2021-plan-3
status: todo
summary: "Upgrade: django-storages 1.8 → 1.12"
track: server
untested: false
why: Keeps the later steps compatible.
FROM:
  - "[[Release/django-storages-1.8]]"
MOVES:
  - from: django-storages-1.8
    lockstep: false
    target: "[[Release/django-storages-1.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-4]]"
---

Why now:
- Keeps the later steps compatible.

Safe because:
- django-storages 1.12.3 supports Django 3.1 (classifier).
- django-storages 1.12.3 supports Python 3.7 (classifier).
