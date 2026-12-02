---
type: Release
cycle: "4.3"
latest: 4.3.1
lts: false
name: celery-4.3
needs:
  - billiard<4.0,>=3.6.0
  - kombu<5.0,>=4.4.0
  - vine<5.0.0,>=1.3.0
product: celery
registry_source: https://pypi.org/project/celery/4.3.1/
released:
  __type: date
  value: 2019-03-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/celery-4.4]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/4.3.1/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/celery/4.3.1/
    target: "[[Release/python-3.9]]"
---

Celery 4.3, latest patch 4.3.1, released 2019-03-31.
