---
type: Release
cycle: "4.10"
latest: 4.10.0
lts: false
name: django-health-check-4.10
needs:
  - dnspython>=2.0.0
product: django-health-check
registry_source: https://pypi.org/project/django-health-check/4.10.0/
released:
  __type: date
  value: 2026-10-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.10.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.10.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.10.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.10.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.10.0/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/django-health-check-4.11]]"
RELEASE_OF:
  - "[[Product/django-health-check]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.10.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.10.0/
    spec: Python 3.14–3.15
    target: "[[Product/python]]"
---

django-health-check 4.10, latest patch 4.10.0, released 2026-10-10.
