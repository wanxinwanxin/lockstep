---
type: Release
breaking: Celery 5 has a new command-line interface, so worker and beat commands change
breaking_source: https://docs.celeryq.dev/en/stable/history/whatsnew-5.0.html
cycle: "5.0"
latest: 5.0.5
lts: false
name: celery-5.0
needs:
  - billiard<4.0,>=3.6.3.0
  - click-didyoumean>=0.0.3
  - click-plugins>=1.1.1
  - click-repl>=0.1.6
  - kombu<6.0,>=5.0.0
  - vine<6.0,>=5.0.0
product: celery
registry_source: https://pypi.org/project/celery/5.0.5/
released:
  __type: date
  value: 2020-09-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/click-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.0.5/
    target: "[[Release/click-7.1]]"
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
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.0.5/
    spec: click 7.0–7.1 (<8.0,>=7.0)
    target: "[[Product/click]]"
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

Celery 5.0, latest patch 5.0.5, released 2020-09-24. Breaking release: Celery 5 has a new command-line interface, so worker and beat commands change (https://docs.celeryq.dev/en/stable/history/whatsnew-5.0.html).
