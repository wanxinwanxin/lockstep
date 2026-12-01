---
type: Step
action: lockstep
lockstep: true
n: 5
name: django-on-docker-2020-plan-5
status: todo
summary: "Upgrade: psycopg2-binary 2.8 → 2.9 — in lockstep with Python 3.8 → 3.12"
track: server
why: |-
  Python 3.8 is past end of life (2024-10-07). Lockstep: psycopg2-binary 2.9.13 does not support Python 3.8 (declares Python 3.10–3.15; wheel) — so both change in one deploy.
BECAUSE:
  - reason: |-
      Lockstep: psycopg2-binary 2.9.13 does not support Python 3.8 (declares Python 3.10–3.15; wheel) — so both change in one deploy.
    source: ""
    target: "[[Release/python-3.8]]"
FROM:
  - "[[Release/psycopg2-binary-2.8]]"
  - "[[Release/python-3.8]]"
MOVES:
  - from: psycopg2-binary-2.8
    lockstep: false
    target: "[[Release/psycopg2-binary-2.9]]"
  - from: python-3.8
    lockstep: true
    target: "[[Release/python-3.12]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-6]]"
---

Why now:
- Python 3.8 is past end of life (2024-10-07).
- Lockstep: psycopg2-binary 2.9.13 does not support Python 3.8 (declares Python 3.10–3.15; wheel) — so both change in one deploy.

Safe because:
- psycopg2-binary 2.9.13 supports Python 3.12 (wheel).
- Django 4.2.30 supports Python 3.12 (classifier).
- Gunicorn 23.0.0 supports Python 3.12 (classifier).
