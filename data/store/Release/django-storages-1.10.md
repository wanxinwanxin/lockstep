---
type: Release
cycle: "1.10"
latest: 1.10.1
lts: false
name: django-storages-1.10
product: django-storages
registry_source: https://pypi.org/project/django-storages/1.10.1/
released:
  __type: date
  value: 2020-08-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/django-storages-1.11]]"
RELEASE_OF:
  - "[[Product/django-storages]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    spec: Django 2.2, 3.0, 3.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-storages/1.10.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

django-storages 1.10, latest patch 1.10.1, released 2020-08-31.
