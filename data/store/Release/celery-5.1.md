---
type: Release
cycle: "5.1"
latest: 5.1.2
lts: false
name: celery-5.1
product: celery
registry_source: https://pypi.org/project/celery/5.1.2/
released:
  __type: date
  value: 2021-05-23
COMPATIBLE_WITH:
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
  - evidence: classifier
    source: https://pypi.org/project/celery/5.1.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

Celery 5.1, latest patch 5.1.2, released 2021-05-23.
