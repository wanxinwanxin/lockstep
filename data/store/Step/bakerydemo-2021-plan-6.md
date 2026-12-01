---
type: Step
action: upgrade
lockstep: false
n: 6
name: bakerydemo-2021-plan-6
status: todo
summary: "Upgrade: Python 3.7 → 3.8"
track: server
untested: false
why: |-
  Python 3.7 is past end of life (2023-06-27). Must happen before step 7: Wagtail 5.2.8 does not support Python 3.7 (declares Python 3.8–3.11; evidence: classifier).
BECAUSE:
  - reason: end of life 2023-06-27
    source: https://endoflife.date/python
    target: "[[Release/python-3.7]]"
  - reason: Wagtail 5.2 does not support Python 3.7
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/wagtail-5.2]]"
FROM:
  - "[[Release/python-3.7]]"
MOVES:
  - from: python-3.7
    lockstep: false
    target: "[[Release/python-3.8]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-7]]"
---

Why now:
- Python 3.7 is past end of life (2023-06-27).
- Must happen before step 7: Wagtail 5.2.8 does not support Python 3.7 (declares Python 3.8–3.11; evidence: classifier).

Safe because:
- Django 3.2.25 supports Python 3.8 (classifier).
- django-storages 1.12.3 supports Python 3.8 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.8 (wheel).
- Wagtail 2.13.5 supports Python 3.8 (classifier).
- WhiteNoise 6.0.0 supports Python 3.8 (classifier).
