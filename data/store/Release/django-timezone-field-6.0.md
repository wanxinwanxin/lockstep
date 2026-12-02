---
type: Release
cycle: "6.0"
latest: 6.0.1
lts: false
name: django-timezone-field-6.0
needs:
  - backports-zoneinfo<0.3.0,>=0.2.1; python_version < "3.9"
product: django-timezone-field
registry_source: https://pypi.org/project/django-timezone-field/6.0.1/
released:
  __type: date
  value: 2023-08-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-timezone-field-6.1]]"
RELEASE_OF:
  - "[[Product/django-timezone-field]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/6.0.1/
    target: "[[Release/python-3.15]]"
---

django-timezone-field 6.0, latest patch 6.0.1, released 2023-08-21.
