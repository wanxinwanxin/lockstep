---
type: Release
cycle: "4.11"
latest: 4.11.4
lts: false
name: django-health-check-4.11
needs:
  - dnspython>=2
product: django-health-check
registry_source: https://pypi.org/project/django-health-check/4.11.4/
released:
  __type: date
  value: 2026-10-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.11.4/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.11.4/
    target: "[[Release/django-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/4.11.4/
    target: "[[Release/httpx-0.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/4.11.4/
    target: "[[Release/httpx-0.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/4.11.4/
    target: "[[Release/httpx-0.29]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.11.4/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.11.4/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/django-health-check]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.11.4/
    spec: Django 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/4.11.4/
    spec: httpx 0.27–0.29 (>=0.27)
    target: "[[Product/httpx]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.11.4/
    spec: Python 3.14–3.15
    target: "[[Product/python]]"
---

django-health-check 4.11, latest patch 4.11.4, released 2026-10-24.
