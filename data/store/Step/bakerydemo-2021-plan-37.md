---
type: Step
action: upgrade
breaking:
  - |-
    python-3.12: Python 3.12 removed distutils, imp, asynchat and asyncore (https://docs.python.org/3/whatsnew/3.12.html)
lockstep: false
n: 37
name: bakerydemo-2021-plan-37
status: todo
summary: "Upgrade: Python 3.10 → 3.12"
track: server
untested: false
unverified: false
why: |-
  Python 3.10 is past end of life (2026-10-01). Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2026-10-01
    source: https://endoflife.date/python
    target: "[[Release/python-3.10]]"
  - reason: "breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore"
    source: https://docs.python.org/3/whatsnew/3.12.html
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/python-3.10]]"
MOVES:
  - from: python-3.10
    lockstep: false
    target: "[[Release/python-3.12]]"
---

Why now:
- Python 3.10 is past end of life (2026-10-01).
- Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 5.2.19 supports Python 3.12 (classifier).
- django-storages 1.14.6 supports Python 3.12 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.12 (classifier).
- Wagtail 7.4.4 supports Python 3.12 (classifier).
- WhiteNoise 6.12.0 supports Python 3.12 (classifier).
