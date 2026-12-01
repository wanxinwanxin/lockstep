---
type: Release
cycle: "5.7"
latest: 5.7.0
lts: false
name: celery-5.7
product: celery
registry_source: https://pypi.org/project/celery/5.7.0/
released:
  __type: date
  value: 2026-11-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.14]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.15]]"
---

Celery 5.7, latest patch 5.7.0, released 2026-11-05.
