---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 12
name: bakerydemo-2021-plan-12
status: todo
summary: "Upgrade: Python 3.7 → 3.10"
track: server
untested: false
unverified: false
why: |-
  Python 3.7 is past end of life (2023-06-27). Must happen before step 13: Django 4.0.10 does not support Python 3.7 (declares Python 3.8–3.10; evidence: classifier).
BECAUSE:
  - reason: Django 4.0 does not support Python 3.7
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/django-4.0]]"
  - reason: end of life 2023-06-27
    source: https://endoflife.date/python
    target: "[[Release/python-3.7]]"
FROM:
  - "[[Release/python-3.7]]"
MOVES:
  - from: python-3.7
    lockstep: false
    target: "[[Release/python-3.10]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-13]]"
---

Why now:
- Python 3.7 is past end of life (2023-06-27).
- Must happen before step 13: Django 4.0.10 does not support Python 3.7 (declares Python 3.8–3.10; evidence: classifier).

Declared compatible:
- Django 3.2.25 supports Python 3.10 (classifier).
- django-storages 1.13.2 supports Python 3.10 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.10 (classifier).
- Wagtail 4.0.4 supports Python 3.10 (classifier).
- WhiteNoise 6.0.0 supports Python 3.10 (classifier).
