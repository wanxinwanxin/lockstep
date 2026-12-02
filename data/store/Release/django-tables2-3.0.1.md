---
type: Release
cycle: 3.0.1
latest: 3.0.1
lts: false
name: django-tables2-3.0.1
product: django-tables2
registry_source: https://pypi.org/project/django-tables2/3.0.1/
released:
  __type: date
  value: 2026-08-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/python-3.14]]"
RELEASE_OF:
  - "[[Product/django-tables2]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/3.0.1/
    spec: Python 3.11–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-tables2/3.0.1/
    target: "[[Release/python-3.15]]"
---

django-tables2 3.0.1, latest patch 3.0.1, released 2026-08-30.
