---
type: Release
cycle: "2.8"
latest: 2.8.0
lts: false
name: django-tables2-2.8
product: django-tables2
registry_source: https://pypi.org/project/django-tables2/2.8.0/
released:
  __type: date
  value: 2025-11-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-tables2-3.0.0]]"
RELEASE_OF:
  - "[[Product/django-tables2]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    spec: Django 4.2, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tables2/2.8.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.1, 5.2
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-tables2/2.8.0/
    target: "[[Release/python-3.15]]"
---

django-tables2 2.8, latest patch 2.8.0, released 2025-11-21.
