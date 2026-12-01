---
type: Release
cycle: "25.2"
latest: "25.2"
lts: false
name: django-filter-25.2
product: django-filter
registry_source: https://pypi.org/project/django-filter/25.2/
released:
  __type: date
  value: 2025-10-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/django-filter-26.1]]"
RELEASE_OF:
  - "[[Product/django-filter]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-filter/25.2/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-filter/25.2/
    target: "[[Release/python-3.15]]"
---

django-filter 25.2, latest patch 25.2, released 2025-10-05.
