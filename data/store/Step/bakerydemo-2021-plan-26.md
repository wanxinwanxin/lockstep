---
type: Step
action: upgrade
lockstep: false
n: 26
name: bakerydemo-2021-plan-26
status: todo
summary: "Upgrade: Python 3.8 → 3.12"
track: server
untested: false
why: |-
  Python 3.8 is past end of life (2024-10-07). Must happen before step 27: Django 5.0.14 does not support Python 3.8 (declares Python 3.10–3.12; evidence: classifier).
BECAUSE:
  - reason: Django 5.0 does not support Python 3.8
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/django-5.0]]"
  - reason: end of life 2024-10-07
    source: https://endoflife.date/python
    target: "[[Release/python-3.8]]"
FROM:
  - "[[Release/python-3.8]]"
MOVES:
  - from: python-3.8
    lockstep: false
    target: "[[Release/python-3.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-27]]"
---

Why now:
- Python 3.8 is past end of life (2024-10-07).
- Must happen before step 27: Django 5.0.14 does not support Python 3.8 (declares Python 3.10–3.12; evidence: classifier).

Safe because:
- Django 4.2.30 supports Python 3.12 (classifier).
- django-storages 1.14.6 supports Python 3.12 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.12 (classifier).
- Wagtail 6.2.4 supports Python 3.12 (classifier).
- WhiteNoise 6.7.0 supports Python 3.12 (classifier).
