---
type: Step
action: upgrade
breaking:
  - |-
    python-3.10: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import (https://docs.python.org/3/whatsnew/3.10.html#removed)
  - |-
    python-3.12: Python 3.12 removed distutils, imp, asynchat and asyncore (https://docs.python.org/3/whatsnew/3.12.html)
bumps: []
edits: []
lockstep: false
major: []
n: 11
name: mlh-flask-starter-plan-11
outside_test:
  - |-
    chardet 3.0.4 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
  - "flask-misaka 1.0.0 declares Python 3.3 (classifier): 3.12 is newer than it says"
  - |-
    misaka 2.1.1 declares Python 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
  - |-
    python-editor 1.0.3 declares Python 3.3, 3.4, 3.5 (classifier): 3.12 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Python 3.8 → 3.12"
track: server
unchecked_pins:
  - mako 1.0.7 says nothing about which Python it supports
untested: false
unverified: false
why: |-
  Python 3.8 is past end of life (2024-10-07). Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step. Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: |-
      breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import
    source: https://docs.python.org/3/whatsnew/3.10.html#removed
    target: "[[Release/python-3.10]]"
  - reason: "breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore"
    source: https://docs.python.org/3/whatsnew/3.12.html
    target: "[[Release/python-3.12]]"
  - reason: end of life 2024-10-07
    source: https://endoflife.date/python
    target: "[[Release/python-3.8]]"
FROM:
  - "[[Release/python-3.8]]"
MOVES:
  - from: python-3.8
    lockstep: false
    target: "[[Release/python-3.12]]"
---

Why now:
- Python 3.8 is past end of life (2024-10-07).
- Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- alembic 1.14.1 supports Python 3.12 (classifier).
- certifi 2025.4.26 supports Python 3.12 (classifier).
- cffi 1.17.1 supports Python 3.12 (wheel).
- click 8.0.4 supports Python 3.12 (requires_python).
- Flask 2.2.5 supports Python 3.12 (requires_python).
- Flask-SQLAlchemy 3.0.5 supports Python 3.12 (requires_python).
- Gunicorn 23.0.0 supports Python 3.12 (classifier).
- idna 3.10 supports Python 3.12 (classifier).
- itsdangerous 2.0.1 supports Python 3.12 (requires_python).
- Jinja2 3.0.3 supports Python 3.12 (requires_python).
- MarkupSafe 2.1.5 supports Python 3.12 (wheel).
- psycopg2 (source build) 2.9.9 supports Python 3.12 (classifier).
- pycparser 2.23 supports Python 3.12 (classifier).
- python-dotenv 1.0.1 supports Python 3.12 (classifier).
- Requests 2.32.4 supports Python 3.12 (classifier).
- six 1.17.0 supports Python 3.12 (requires_python).
- SQLAlchemy 1.4.54 supports Python 3.12 (wheel).
- urllib3 1.26.20 supports Python 3.12 (classifier).
- Werkzeug 2.2.3 supports Python 3.12 (requires_python).

Test (pins outside the graph, or set aside):
- chardet 3.0.4 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
- flask-misaka 1.0.0 declares Python 3.3 (classifier): 3.12 is newer than it says
- misaka 2.1.1 declares Python 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
- python-editor 1.0.3 declares Python 3.3, 3.4, 3.5 (classifier): 3.12 is newer than it says

Not checked (pins outside the graph):
- mako 1.0.7 says nothing about which Python it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
