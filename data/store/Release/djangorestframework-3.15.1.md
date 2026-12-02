---
type: Release
cycle: 3.15.1
latest: 3.15.1
lts: false
name: djangorestframework-3.15.1
needs:
  - backports-zoneinfo; python_version < "3.9"
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.15.1/
released:
  __type: date
  value: 2024-03-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/djangorestframework-3.15.2]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    spec: Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.1/
    spec: Python 3.6–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/python-3.15]]"
---

Django REST framework 3.15.1, latest patch 3.15.1, released 2024-03-16.
