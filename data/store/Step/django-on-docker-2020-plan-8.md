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
n: 8
name: django-on-docker-2020-plan-8
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Python 3.8 → 3.12"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Python 3.8 is past end of life (2024-10-07). Must happen before step 9: Django 5.0.14 does not support Python 3.8 (declares Python 3.10–3.12; evidence: classifier). Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step. Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Django 5.0 does not support Python 3.8
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/django-5.0]]"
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
THEN:
  - "[[Step/django-on-docker-2020-plan-9]]"
---

Why now:
- Python 3.8 is past end of life (2024-10-07).
- Must happen before step 9: Django 5.0.14 does not support Python 3.8 (declares Python 3.10–3.12; evidence: classifier).
- Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 4.2.30 supports Python 3.12 (classifier).
- Gunicorn 23.0.0 supports Python 3.12 (classifier).
- psycopg2-binary 2.9.10 supports Python 3.12 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
