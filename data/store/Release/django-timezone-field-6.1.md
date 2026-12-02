---
type: Release
cycle: "6.1"
latest: 6.1.0
lts: false
name: django-timezone-field-6.1
needs:
  - backports-zoneinfo<0.3.0,>=0.2.1; python_version < "3.9"
product: django-timezone-field
registry_source: https://pypi.org/project/django-timezone-field/6.1.0/
released:
  __type: date
  value: 2023-11-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-timezone-field-7.0]]"
RELEASE_OF:
  - "[[Product/django-timezone-field]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    spec: Django 3.2, 4.0, 4.1, 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2, 5.0
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2, 5.0
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/django-5.2]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-timezone-field/6.1.0/
    target: "[[Release/python-3.15]]"
---

django-timezone-field 6.1, latest patch 6.1.0, released 2023-11-25.
