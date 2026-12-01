---
type: Release
cycle: "3.12"
latest: 3.12.4
lts: false
name: djangorestframework-3.12
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.12.4/
released:
  __type: date
  value: 2020-09-28
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/djangorestframework-3.13]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    spec: Django 2.2–3.1 (Django 2.2, 3.0, 3.1)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.12.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

Django REST framework 3.12, latest patch 3.12.4, released 2020-09-28.
