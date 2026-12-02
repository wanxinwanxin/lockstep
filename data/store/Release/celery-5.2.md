---
type: Release
cycle: "5.2"
latest: 5.2.7
lts: false
name: celery-5.2
needs:
  - billiard<4.0,>=3.6.4.0
  - click-didyoumean>=0.0.3
  - click-plugins>=1.1.1
  - click-repl>=0.2.0
  - kombu<6.0,>=5.2.3
  - vine<6.0,>=5.0.0
product: celery
registry_source: https://pypi.org/project/celery/5.2.7/
released:
  __type: date
  value: 2021-11-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/click-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/click-8.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/celery-5.3]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    spec: click 8.0–8.5 (<9.0,>=8.0.3)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    spec: importlib-metadata 1.7.0–4.13.0 (>=1.4.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.2.7/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.2.7/
    spec: pytz 2021–2026 (>=2021.3)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=1.4.0, written when 4.x was the newest
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/celery/5.2.7/
    target: "[[Release/python-3.15]]"
---

Celery 5.2, latest patch 5.2.7, released 2021-11-08.
