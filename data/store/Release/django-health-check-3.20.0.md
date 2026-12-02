---
type: Release
cycle: 3.20.0
latest: 3.20.0
lts: false
name: django-health-check-3.20.0
product: django-health-check
registry_source: https://pypi.org/project/django-health-check/3.20.0/
released:
  __type: date
  value: 2025-06-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-health-check-3.20.8]]"
RELEASE_OF:
  - "[[Product/django-health-check]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    spec: Django 4.2, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.20.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.2
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.2
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-health-check/3.20.0/
    target: "[[Release/python-3.15]]"
---

django-health-check 3.20.0, latest patch 3.20.0, released 2025-06-16.
