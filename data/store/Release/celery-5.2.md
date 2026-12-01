---
type: Release
cycle: "5.2"
latest: 5.2.7
lts: false
name: celery-5.2
product: celery
registry_source: https://pypi.org/project/celery/5.2.7/
released:
  __type: date
  value: 2021-11-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/celery-5.3]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.15]]"
---

Celery 5.2, latest patch 5.2.7, released 2021-11-08.
