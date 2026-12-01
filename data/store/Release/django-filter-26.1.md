---
type: Release
cycle: "26.1"
latest: "26.1"
lts: false
name: django-filter-26.1
product: django-filter
registry_source: https://pypi.org/project/django-filter/26.1/
released:
  __type: date
  value: 2026-07-11
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-filter-26.2]]"
RELEASE_OF:
  - "[[Product/django-filter]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/26.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-filter/26.1/
    target: "[[Release/python-3.15]]"
---

django-filter 26.1, latest patch 26.1, released 2026-07-11.
