---
type: Release
cycle: "3.2"
latest: 3.2.1
lts: false
name: django-cors-headers-3.2
product: django-cors-headers
registry_source: https://pypi.org/project/django-cors-headers/3.2.1/
released:
  __type: date
  value: 2019-11-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.2.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.2.1/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.2.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.2.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.2.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/django-cors-headers-3.3]]"
RELEASE_OF:
  - "[[Product/django-cors-headers]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.2.1/
    spec: Django 1.11, 2.0, 2.1, 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.2.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

django-cors-headers 3.2, latest patch 3.2.1, released 2019-11-15.
