---
type: Release
cycle: "5.5"
latest: 5.5.3
lts: false
name: celery-5.5
needs:
  - backports-zoneinfo>=0.2.1; python_version < "3.9"
  - billiard<5.0,>=4.2.1
  - click-didyoumean>=0.3.0
  - click-plugins>=1.1.1
  - click-repl>=0.2.0
  - kombu<5.6,>=5.5.2
  - vine<6.0,>=5.1.0
product: celery
registry_source: https://pypi.org/project/celery/5.5.3/
released:
  __type: date
  value: 2025-03-31
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/click-8.5]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/celery-5.6]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    spec: click 8.1–8.5 (<9.0,>=8.1.2)
    target: "[[Product/click]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.5.3/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.5.3/
    spec: python-dateutil 2.8–2.9 (>=2.8.2)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-3.15]]"
  - declared: python-dateutil >=2.8.2, written when 2.x was the newest
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.8.2, written when 2.x was the newest
    source: https://pypi.org/project/celery/5.5.3/
    target: "[[Release/python-dateutil-4.0]]"
---

Celery 5.5, latest patch 5.5.3, released 2025-03-31.
