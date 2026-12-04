---
type: Step
action: upgrade
breaking: []
bumps: []
edits: []
lockstep: false
major: []
n: 9
name: mlh-flask-starter-plan-9
outside_test:
  - |-
    chardet 3.0.4 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.8 is newer than it says
  - "flask-misaka 1.0.0 declares Python 3.3 (classifier): 3.8 is newer than it says"
  - |-
    misaka 2.1.1 declares Python 3.4, 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says
  - |-
    python-editor 1.0.3 declares Python 3.3, 3.4, 3.5 (classifier): 3.8 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Python 3.7 → 3.8"
track: server
unchecked_pins:
  - mako 1.0.7 says nothing about which Python it supports
untested: false
unverified: false
why: |-
  Python 3.7 is past end of life (2023-06-27). Must happen before step 10: alembic 1.14.1 does not support Python 3.7 (declares Python 3.8–3.12; evidence: classifier).
BECAUSE:
  - reason: alembic 1.14 does not support Python 3.7
    source: https://pypi.org/project/alembic/1.14.1/
    target: "[[Release/alembic-1.14]]"
  - reason: end of life 2023-06-27
    source: https://endoflife.date/python
    target: "[[Release/python-3.7]]"
FROM:
  - "[[Release/python-3.7]]"
MOVES:
  - from: python-3.7
    lockstep: false
    target: "[[Release/python-3.8]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-10]]"
---

Why now:
- Python 3.7 is past end of life (2023-06-27).
- Must happen before step 10: alembic 1.14.1 does not support Python 3.7 (declares Python 3.8–3.12; evidence: classifier).

Declared compatible:
- alembic 1.12.1 supports Python 3.8 (classifier).
- certifi 2025.4.26 supports Python 3.8 (classifier).
- cffi 1.15.1 supports Python 3.8 (wheel).
- click 8.0.4 supports Python 3.8 (requires_python).
- Flask 2.2.5 supports Python 3.8 (requires_python).
- Flask-SQLAlchemy 3.0.5 supports Python 3.8 (requires_python).
- Gunicorn 23.0.0 supports Python 3.8 (classifier).
- idna 3.10 supports Python 3.8 (classifier).
- itsdangerous 2.0.1 supports Python 3.8 (requires_python).
- Jinja2 3.0.3 supports Python 3.8 (requires_python).
- MarkupSafe 2.1.5 supports Python 3.8 (wheel).
- psycopg2 (source build) 2.9.9 supports Python 3.8 (classifier).
- pycparser 2.21 supports Python 3.8 (classifier).
- python-dotenv 0.21.1 supports Python 3.8 (classifier).
- Requests 2.31.0 supports Python 3.8 (classifier).
- six 1.17.0 supports Python 3.8 (requires_python).
- SQLAlchemy 1.4.54 supports Python 3.8 (wheel).
- urllib3 1.26.20 supports Python 3.8 (classifier).
- Werkzeug 2.2.3 supports Python 3.8 (requires_python).

Test (pins outside the graph, or set aside):
- chardet 3.0.4 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.8 is newer than it says
- flask-misaka 1.0.0 declares Python 3.3 (classifier): 3.8 is newer than it says
- misaka 2.1.1 declares Python 3.4, 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says
- python-editor 1.0.3 declares Python 3.3, 3.4, 3.5 (classifier): 3.8 is newer than it says

Not checked (pins outside the graph):
- mako 1.0.7 says nothing about which Python it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
