---
type: Release
cycle: "5.4"
latest: 5.4.0
lts: false
name: celery-5.4
product: celery
registry_source: https://pypi.org/project/celery/5.4.0/
released:
  __type: date
  value: 2024-04-17
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/celery-5.5]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.4.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.4.0/
    target: "[[Release/python-3.15]]"
---

Celery 5.4, latest patch 5.4.0, released 2024-04-17.
