---
type: Release
cycle: 3.20.8
latest: 3.20.8
lts: false
name: django-health-check-3.20.8
product: django-health-check
registry_source: https://pypi.org/project/django-health-check/3.20.8/
released:
  __type: date
  value: 2025-12-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-health-check-3.21]]"
RELEASE_OF:
  - "[[Product/django-health-check]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    spec: Django 4.2, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.8/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.2, 6.0
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-health-check/3.20.8/
    target: "[[Release/python-3.15]]"
---

django-health-check 3.20.8, latest patch 3.20.8, released 2025-12-19.
