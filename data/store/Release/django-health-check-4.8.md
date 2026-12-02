---
type: Release
cycle: "4.8"
latest: 4.8.0
lts: false
name: django-health-check-4.8
needs:
  - dnspython>=2.0.0
product: django-health-check
registry_source: https://pypi.org/project/django-health-check/4.8.0/
released:
  __type: date
  value: 2026-10-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-health-check-4.9]]"
RELEASE_OF:
  - "[[Product/django-health-check]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.8.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-health-check/4.8.0/
    target: "[[Release/python-3.15]]"
---

django-health-check 4.8, latest patch 4.8.0, released 2026-10-02.
