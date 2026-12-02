---
type: Release
cycle: "4.0"
latest: 4.0.2
lts: false
name: celery-4.0
needs:
  - billiard<3.6.0,>=3.5.0.2
  - kombu<5.0,>=4.0.2
product: celery
registry_source: https://pypi.org/project/celery/4.0.2/
released:
  __type: date
  value: 2016-11-04
NEXT:
  - "[[Release/celery-4.1]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/4.0.2/
    spec: Python none
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.6]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/celery/4.0.2/
    target: "[[Release/python-3.9]]"
---

Celery 4.0, latest patch 4.0.2, released 2016-11-04.
