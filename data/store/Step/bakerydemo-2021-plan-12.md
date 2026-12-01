---
type: Step
action: upgrade
lockstep: false
n: 12
name: bakerydemo-2021-plan-12
status: todo
summary: "Upgrade: Python 3.8 → 3.12"
track: server
untested: false
why: |-
  Python 3.8 is past end of life (2024-10-07). Must happen before step 13: Wagtail 7.3.4 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier).
BECAUSE:
  - reason: end of life 2024-10-07
    source: https://endoflife.date/python
    target: "[[Release/python-3.8]]"
  - reason: Wagtail 7.3 does not support Python 3.8
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/wagtail-7.3]]"
FROM:
  - "[[Release/python-3.8]]"
MOVES:
  - from: python-3.8
    lockstep: false
    target: "[[Release/python-3.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-13]]"
---

Why now:
- Python 3.8 is past end of life (2024-10-07).
- Must happen before step 13: Wagtail 7.3.4 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier).

Safe because:
- Django 4.2.30 supports Python 3.12 (classifier).
- django-storages 1.14.6 supports Python 3.12 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.12 (wheel).
- Wagtail 6.0.6 supports Python 3.12 (classifier).
- WhiteNoise 6.7.0 supports Python 3.12 (classifier).
