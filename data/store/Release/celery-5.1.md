---
type: Release
cycle: "5.1"
latest: 5.1.2
lts: false
name: celery-5.1
needs:
  - billiard<4.0,>=3.6.4.0
  - click-didyoumean>=0.0.3
  - click-plugins>=1.1.1
  - click-repl>=0.1.6
  - kombu<6.0,>=5.1.0
  - vine<6.0,>=5.0.0
product: celery
registry_source: https://pypi.org/project/celery/5.1.2/
released:
  __type: date
  value: 2021-05-23
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/click-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/click-7.1]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/celery-5.2]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.1.2/
    spec: click 7.0–7.1 (<8.0,>=7.0)
    target: "[[Product/click]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.1.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/celery/5.1.2/
    target: "[[Release/python-3.15]]"
---

Celery 5.1, latest patch 5.1.2, released 2021-05-23.
