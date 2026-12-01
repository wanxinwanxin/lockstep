---
type: Step
action: upgrade
lockstep: false
n: 6
name: django-on-docker-2020-plan-6
status: todo
summary: "Upgrade: Python 3.8 → 3.12"
track: server
untested: false
why: |-
  Python 3.8 is past end of life (2024-10-07). Must happen before step 7: Django 5.2.19 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier).
BECAUSE:
  - reason: Django 5.2 does not support Python 3.8
    source: https://pypi.org/project/django/5.2.19/
    target: "[[Release/django-5.2]]"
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
  - "[[Step/django-on-docker-2020-plan-7]]"
---

Why now:
- Python 3.8 is past end of life (2024-10-07).
- Must happen before step 7: Django 5.2.19 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier).

Safe because:
- Django 4.2.30 supports Python 3.12 (classifier).
- Gunicorn 23.0.0 supports Python 3.12 (classifier).
- psycopg2-binary 2.9.10 supports Python 3.12 (wheel).
