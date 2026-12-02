---
type: Release
cycle: "5.6"
latest: 5.6.3
lts: false
name: celery-5.6
product: celery
registry_source: https://pypi.org/project/celery/5.6.3/
released:
  __type: date
  value: 2025-11-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/click-8.5]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-dateutil-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-dateutil-4.0]]"
NEXT:
  - "[[Release/celery-5.7]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    spec: click 8.1–8.5 (<9.0,>=8.1.2)
    target: "[[Product/click]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.6.3/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.6.3/
    spec: python-dateutil 2.8–4.0 (>=2.8.2)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/celery/5.6.3/
    target: "[[Release/python-3.15]]"
---

Celery 5.6, latest patch 5.6.3, released 2025-11-30.
