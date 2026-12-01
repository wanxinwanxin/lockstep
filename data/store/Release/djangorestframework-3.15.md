---
type: Release
cycle: "3.15"
latest: 3.15.2
lts: false
name: djangorestframework-3.15
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.15.2/
released:
  __type: date
  value: 2024-03-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/djangorestframework-3.16]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    spec: Django 4.2–5.0 (Django 4.2, 5.0)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.15.2/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
---

Django REST framework 3.15, latest patch 3.15.2, released 2024-03-16.
