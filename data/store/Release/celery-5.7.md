---
type: Release
cycle: "5.7"
latest: 5.7.0
lts: false
name: celery-5.7
needs:
  - billiard>=4.3.2
  - click-didyoumean>=0.3.1
  - click-plugins>=1.1.1.2
  - click-repl>=0.4.1
  - exceptiongroup>=1.3.1; python_version < "3.11"
  - kombu>=5.7.0
  - vine<6.0,>=5.1.0
product: celery
registry_source: https://pypi.org/project/celery/5.7.0/
released:
  __type: date
  value: 2026-11-05
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/click-8.5]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-dateutil-2.9]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.7.0/
    spec: click 8.3–8.5 (<9.0,>=8.3.1)
    target: "[[Product/click]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.7.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.7.0/
    spec: python-dateutil 2.9 (==2.9.0.post0)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/celery/5.7.0/
    target: "[[Release/python-3.15]]"
---

Celery 5.7, latest patch 5.7.0, released 2026-11-05.
