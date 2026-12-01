---
type: Release
cycle: "3.11"
latest: 3.11.2
lts: false
name: djangorestframework-3.11
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.11.2/
released:
  __type: date
  value: 2019-12-12
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.11.2/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.11.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.11.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.11.2/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/djangorestframework-3.12]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.11.2/
    spec: Django 2.2 (Django 1.11, 2.0, 2.1, 2.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.11.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

Django REST framework 3.11, latest patch 3.11.2, released 2019-12-12.
