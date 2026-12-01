---
type: Release
cycle: "5.0"
latest: 5.0.5
lts: false
name: celery-5.0
product: celery
registry_source: https://pypi.org/project/celery/5.0.5/
released:
  __type: date
  value: 2020-09-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/celery-5.1]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/5.0.5/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/python-3.9]]"
---

Celery 5.0, latest patch 5.0.5, released 2020-09-24.
