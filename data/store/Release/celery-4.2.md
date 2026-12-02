---
type: Release
cycle: "4.2"
latest: 4.2.2
lts: false
name: celery-4.2
needs:
  - billiard<3.6.0,>=3.5.0.2
  - kombu<4.4,>=4.2.0
product: celery
registry_source: https://pypi.org/project/celery/4.2.2/
released:
  __type: date
  value: 2018-06-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/celery-4.3]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/celery/4.2.2/
    spec: Python 3.6
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/celery/4.2.2/
    target: "[[Release/python-3.9]]"
---

Celery 4.2, latest patch 4.2.2, released 2018-06-10.
