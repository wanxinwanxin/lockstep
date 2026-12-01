---
type: Release
cycle: "3.12"
latest: 3.12.0
lts: false
name: django-cors-headers-3.12
product: django-cors-headers
registry_source: https://pypi.org/project/django-cors-headers/3.12.0/
released:
  __type: date
  value: 2022-05-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-cors-headers-3.13]]"
RELEASE_OF:
  - "[[Product/django-cors-headers]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    spec: Django 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.12.0/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

django-cors-headers 3.12, latest patch 3.12.0, released 2022-05-10.
