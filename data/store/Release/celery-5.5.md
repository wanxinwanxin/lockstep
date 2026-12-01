---
type: Release
cycle: "5.5"
latest: 5.5.3
lts: false
name: celery-5.5
product: celery
registry_source: https://pypi.org/project/celery/5.5.3/
released:
  __type: date
  value: 2025-03-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/celery-5.6]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.15]]"
---

Celery 5.5, latest patch 5.5.3, released 2025-03-31.
