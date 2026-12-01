---
type: Step
action: upgrade
lockstep: false
n: 2
name: django-on-docker-2020-plan-2
status: todo
summary: "Upgrade: Gunicorn 20.0 → 23.0"
track: server
why: |-
  Must happen before step 5: Gunicorn 20.0.4 does not support Python 3.12 (declares Python 3.6–3.8; evidence: classifier).
BECAUSE:
  - reason: Gunicorn 20.0 does not support Python 3.12
    source: https://pypi.org/project/gunicorn/20.0.4/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/gunicorn-20.0]]"
MOVES:
  - from: gunicorn-20.0
    lockstep: false
    target: "[[Release/gunicorn-23.0]]"
THEN:
  - "[[Step/django-on-docker-2020-plan-3]]"
---

Why now:
- Must happen before step 5: Gunicorn 20.0.4 does not support Python 3.12 (declares Python 3.6–3.8; evidence: classifier).

Safe because:
- Gunicorn 23.0.0 supports Python 3.8 (classifier).
