---
type: Release
cycle: "3.10"
latest: 3.10.1
lts: false
name: django-cors-headers-3.10
product: django-cors-headers
registry_source: https://pypi.org/project/django-cors-headers/3.10.1/
released:
  __type: date
  value: 2021-10-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-cors-headers-3.11]]"
RELEASE_OF:
  - "[[Product/django-cors-headers]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    spec: Django 2.2, 3.0, 3.1, 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.10.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
---

django-cors-headers 3.10, latest patch 3.10.1, released 2021-10-05.
