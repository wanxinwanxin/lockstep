---
type: Step
action: upgrade
lockstep: false
n: 5
name: bakerydemo-2021-plan-5
status: todo
summary: "Upgrade: Django 3.1 → 3.2"
track: server
untested: false
why: |-
  Django 3.1 is past end of life (2021-12-07). Must happen before step 7: Wagtail 5.2.8 does not support Django 3.1 (declares Django 3.2, 4.1, 4.2, 5.0; evidence: classifier). Django upgrades go one LTS at a time, so Django 3.2 is a stepping stone.
BECAUSE:
  - reason: end of life 2021-12-07
    source: https://endoflife.date/django
    target: "[[Release/django-3.1]]"
  - reason: Wagtail 5.2 does not support Django 3.1
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/wagtail-5.2]]"
FROM:
  - "[[Release/django-3.1]]"
MOVES:
  - from: django-3.1
    lockstep: false
    target: "[[Release/django-3.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-6]]"
---

Why now:
- Django 3.1 is past end of life (2021-12-07).
- Must happen before step 7: Wagtail 5.2.8 does not support Django 3.1 (declares Django 3.2, 4.1, 4.2, 5.0; evidence: classifier).
- Django upgrades go one LTS at a time, so Django 3.2 is a stepping stone.

Safe because:
- Django 3.2.25 supports PostgreSQL 16 (django-docs).
- Django 3.2.25 supports Python 3.7 (classifier).
- django-storages 1.12.3 supports Django 3.2 (classifier).
- Wagtail 2.13.5 supports Django 3.2 (classifier).
- WhiteNoise 6.0.0 supports Django 3.2 (classifier).
