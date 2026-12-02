---
type: Step
action: upgrade
breaking: []
bumps: []
edits: []
lockstep: false
major: []
n: 2
name: mlh-flask-starter-plan-2
outside_test:
  - |-
    chardet 3.0.4 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.7 is newer than it says
  - "flask-misaka 1.0.0 declares Python 3.3 (classifier): 3.7 is newer than it says"
  - |-
    python-editor 1.0.3 declares Python 3.3, 3.4, 3.5 (classifier): 3.7 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Python 3.6 → 3.7"
track: server
unchecked_pins:
  - mako 1.0.7 says nothing about which Python it supports
untested: false
unverified: false
why: |-
  Python 3.6 is past end of life (2021-12-23). Must happen before step 3: Gunicorn 23.0.0 does not support Python 3.6 (declares Python 3.7–3.12; evidence: classifier).
BECAUSE:
  - reason: Gunicorn 23.0 does not support Python 3.6
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/gunicorn-23.0]]"
  - reason: end of life 2021-12-23
    source: https://endoflife.date/python
    target: "[[Release/python-3.6]]"
FROM:
  - "[[Release/python-3.6]]"
MOVES:
  - from: python-3.6
    lockstep: false
    target: "[[Release/python-3.7]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-3]]"
---

Why now:
- Python 3.6 is past end of life (2021-12-23).
- Must happen before step 3: Gunicorn 23.0.0 does not support Python 3.6 (declares Python 3.7–3.12; evidence: classifier).

Declared compatible:
- alembic 1.7.7 supports Python 3.7 (classifier).
- certifi 2025.4.26 supports Python 3.7 (classifier).
- cffi 1.15.1 supports Python 3.7 (wheel).
- click 7.1.2 supports Python 3.7 (requires_python).
- Flask 1.1.4 supports Python 3.7 (classifier).
- Flask-SQLAlchemy 2.5.1 supports Python 3.7 (classifier).
- Gunicorn 21.2.0 supports Python 3.7 (classifier).
- idna 3.10 supports Python 3.7 (classifier).
- itsdangerous 1.1.0 supports Python 3.7 (classifier).
- Jinja2 2.11.3 supports Python 3.7 (classifier).
- MarkupSafe 1.1.1 supports Python 3.7 (wheel).
- psycopg2 (source build) 2.9.8 supports Python 3.7 (classifier).
- pycparser 2.21 supports Python 3.7 (classifier).
- python-dotenv 0.20.0 supports Python 3.7 (classifier).
- Requests 2.27.1 supports Python 3.7 (classifier).
- six 1.17.0 supports Python 3.7 (requires_python).
- SQLAlchemy 1.4.54 supports Python 3.7 (wheel).
- urllib3 1.26.20 supports Python 3.7 (classifier).
- Werkzeug 0.16.1 supports Python 3.7 (classifier).

Test (pins outside the graph):
- chardet 3.0.4 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.7 is newer than it says
- flask-misaka 1.0.0 declares Python 3.3 (classifier): 3.7 is newer than it says
- python-editor 1.0.3 declares Python 3.3, 3.4, 3.5 (classifier): 3.7 is newer than it says

Not checked (pins outside the graph):
- mako 1.0.7 says nothing about which Python it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
