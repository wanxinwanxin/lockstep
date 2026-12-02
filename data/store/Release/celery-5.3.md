---
type: Release
cycle: "5.3"
latest: 5.3.6
lts: false
name: celery-5.3
needs:
  - backports-zoneinfo>=0.2.1; python_version < "3.9"
  - billiard<5.0,>=4.2.0
  - click-didyoumean>=0.3.0
  - click-plugins>=1.1.1
  - click-repl>=0.2.0
  - kombu<6.0,>=5.3.4
  - vine<6.0,>=5.1.0
product: celery
registry_source: https://pypi.org/project/celery/5.3.6/
released:
  __type: date
  value: 2023-06-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/click-8.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/tzdata-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/tzdata-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/tzdata-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/tzdata-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/tzdata-2026]]"
NEXT:
  - "[[Release/celery-5.4]]"
RELEASE_OF:
  - "[[Product/celery]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    spec: click 8.1–8.5 (<9.0,>=8.1.2)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    spec: importlib-metadata 3–6.11.0 (>=3.6)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/celery/5.3.6/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    spec: python-dateutil 2.8–2.9 (>=2.8.2)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/celery/5.3.6/
    spec: tzdata 2022–2026 (>=2022.7)
    target: "[[Product/tzdata]]"
UNDECLARED:
  - declared: importlib-metadata >=3.6, written when 6.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=3.6, written when 6.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=3.6, written when 6.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=3.6, written when 6.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=3.6, written when 6.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=3.6, written when 6.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=3.6, written when 6.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-3.15]]"
  - declared: python-dateutil >=2.8.2, written when 2.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.8.2, written when 2.x was the newest
    source: https://pypi.org/project/celery/5.3.6/
    target: "[[Release/python-dateutil-4.0]]"
---

Celery 5.3, latest patch 5.3.6, released 2023-06-06.
