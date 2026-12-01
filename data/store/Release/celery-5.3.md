---
type: Release
cycle: "5.3"
latest: 5.3.6
lts: false
name: celery-5.3
product: celery
registry_source: https://pypi.org/project/celery/5.3.6/
released:
  __type: date
  value: 2023-06-06
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/celery-5.4]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.15]]"
---

Celery 5.3, latest patch 5.3.6, released 2023-06-06.
