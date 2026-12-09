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
n: 6
name: albumy-plan-6
outside_test:
  - |-
    blinker 1.4 declares Python 3.0, 3.1, 3.2, 3.3, 3.4 (classifier): 3.12 is newer than it says
  - |-
    faker 4.0.2 declares Python 3.5, 3.6, 3.7, 3.8 (classifier): 3.12 is newer than it says
  - |-
    flask-avatars 0.2.2 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
  - |-
    flask-dropzone 1.5.4 declares Python 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
  - |-
    text-unidecode 1.3 declares Python 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
  - |-
    watchdog 0.10.2 declares Python 3.4, 3.5, 3.6, 3.7, 3.8 (classifier): 3.12 is newer than it says
  - |-
    wtforms 2.2.1 declares Python 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Python 3.8 → 3.12"
track: server
unchecked_pins:
  - flask-whooshee 0.7.0 says nothing about which Python it supports
  - pathtools 0.1.2 says nothing about which Python it supports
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
- click 8.0.4 supports Python 3.12 (requires_python).
- Flask 2.2.5 supports Python 3.12 (requires_python).
- Flask-Login 0.6.3 supports Python 3.12 (requires_python).
- Flask-Mail 0.10.0 supports Python 3.12 (requires_python).
- Flask-SQLAlchemy 3.0.5 supports Python 3.12 (requires_python).
- Flask-WTF 1.2.1 supports Python 3.12 (requires_python).
- itsdangerous 2.0.1 supports Python 3.12 (requires_python).
- Jinja2 3.0.3 supports Python 3.12 (requires_python).
- MarkupSafe 2.1.5 supports Python 3.12 (wheel).
- Pillow 10.4.0 supports Python 3.12 (wheel).
- python-dateutil 2.9.0.post0 supports Python 3.12 (classifier).
- python-dotenv 1.0.1 supports Python 3.12 (classifier).
- six 1.17.0 supports Python 3.12 (requires_python).
- SQLAlchemy 1.4.54 supports Python 3.12 (wheel).
- Werkzeug 2.2.3 supports Python 3.12 (requires_python).

Test (pins outside the graph, or set aside):
- blinker 1.4 declares Python 3.0, 3.1, 3.2, 3.3, 3.4 (classifier): 3.12 is newer than it says
- faker 4.0.2 declares Python 3.5, 3.6, 3.7, 3.8 (classifier): 3.12 is newer than it says
- flask-avatars 0.2.2 declares Python 3.3, 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
- flask-dropzone 1.5.4 declares Python 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
- text-unidecode 1.3 declares Python 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
- watchdog 0.10.2 declares Python 3.4, 3.5, 3.6, 3.7, 3.8 (classifier): 3.12 is newer than it says
- wtforms 2.2.1 declares Python 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says

Not checked (pins outside the graph):
- flask-whooshee 0.7.0 says nothing about which Python it supports
- pathtools 0.1.2 says nothing about which Python it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
