---
type: Step
action: upgrade
lockstep: false
n: 10
name: bakerydemo-2021-plan-10
status: todo
summary: "Upgrade: Django 3.2 → 4.2"
track: server
untested: false
why: |-
  Django 3.2 is past end of life (2024-04-01). Must happen before step 11: Wagtail 6.0.6 does not support Django 3.2 (declares Django 4.2, 5.0; evidence: classifier). Django upgrades go one LTS at a time, so Django 4.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2024-04-01
    source: https://endoflife.date/django
    target: "[[Release/django-3.2]]"
  - reason: Wagtail 6.0 does not support Django 3.2
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/wagtail-6.0]]"
FROM:
  - "[[Release/django-3.2]]"
MOVES:
  - from: django-3.2
    lockstep: false
    target: "[[Release/django-4.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-11]]"
---

Why now:
- Django 3.2 is past end of life (2024-04-01).
- Must happen before step 11: Wagtail 6.0.6 does not support Django 3.2 (declares Django 4.2, 5.0; evidence: classifier).
- Django upgrades go one LTS at a time, so Django 4.2 is a stepping stone.

Safe because:
- Django 4.2.30 supports PostgreSQL 16 (django-docs).
- Django 4.2.30 supports Python 3.8 (classifier).
- django-storages 1.14.6 supports Django 4.2 (classifier).
- Wagtail 5.2.8 supports Django 4.2 (classifier).
- WhiteNoise 6.7.0 supports Django 4.2 (classifier).
