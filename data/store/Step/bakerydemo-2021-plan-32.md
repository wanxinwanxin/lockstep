---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 32
name: bakerydemo-2021-plan-32
status: todo
summary: "Upgrade: Django 5.1 → 5.2"
track: server
untested: true
unverified: false
why: |-
  Django 5.1 is past end of life (2025-12-03). Must happen before step 35: Wagtail 7.3.4 does not support Django 5.1 (declares Django 4.2, 5.2, 6.0; evidence: classifier). Test this step: django-storages 1.14.6 does not declare Django 5.2 (it declares Django 3.2, 4.1, 4.2, 5.0, 5.1), but its requirements allow it. No declared plan reaches the goal.
BECAUSE:
  - reason: end of life 2025-12-03
    source: https://endoflife.date/django
    target: "[[Release/django-5.1]]"
  - reason: django-storages 1.14 does not declare Django 5.2; untested
    source: https://pypi.org/project/django-storages/1.14.6/
    target: "[[Release/django-5.2]]"
  - reason: Wagtail 7.3 does not support Django 5.1
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/wagtail-7.3]]"
FROM:
  - "[[Release/django-5.1]]"
MOVES:
  - from: django-5.1
    lockstep: false
    target: "[[Release/django-5.2]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-33]]"
---

Why now:
- Django 5.1 is past end of life (2025-12-03).
- Must happen before step 35: Wagtail 7.3.4 does not support Django 5.1 (declares Django 4.2, 5.2, 6.0; evidence: classifier).
- Test this step: django-storages 1.14.6 does not declare Django 5.2 (it declares Django 3.2, 4.1, 4.2, 5.0, 5.1), but its requirements allow it. No declared plan reaches the goal.

Declared compatible:
- Django 5.2.19 supports PostgreSQL 16 (django-docs).
- Django 5.2.19 supports Python 3.10 (classifier).
- django-storages 1.14.6 with Django 5.2: not declared, but allowed by its requirements (test it).
- Wagtail 7.0.10 supports Django 5.2 (classifier).
- WhiteNoise 6.12.0 supports Django 5.2 (classifier).
