---
type: Release
cycle: "3.10"
latest: 3.10.3
lts: false
name: djangorestframework-3.10
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.10.3/
released:
  __type: date
  value: 2019-07-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.10.3/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.10.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.10.3/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/djangorestframework-3.11]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.10.3/
    spec: Django 2.2 (Django 1.11, 2.0, 2.1, 2.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.10.3/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
---

Django REST framework 3.10, latest patch 3.10.3, released 2019-07-15.
