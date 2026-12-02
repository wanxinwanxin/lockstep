---
type: Release
cycle: "3.22"
latest: 3.22.0
lts: false
name: django-health-check-3.22
product: django-health-check
registry_source: https://pypi.org/project/django-health-check/3.22.0/
released:
  __type: date
  value: 2026-02-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/django-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-5.4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-5.4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-5.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-5.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-5.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-5.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-5.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/psutil-7.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-health-check-3.23]]"
RELEASE_OF:
  - "[[Product/django-health-check]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    spec: Django 4.2, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-health-check/3.22.0/
    spec: psutil 5.4.0–7.2 (any)
    target: "[[Product/psutil]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/3.22.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.2, 6.0
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-health-check/3.22.0/
    target: "[[Release/python-3.15]]"
---

django-health-check 3.22, latest patch 3.22.0, released 2026-02-02.
