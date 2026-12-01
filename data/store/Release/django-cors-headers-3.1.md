---
type: Release
cycle: "3.1"
latest: 3.1.1
lts: false
name: django-cors-headers-3.1
product: django-cors-headers
registry_source: https://pypi.org/project/django-cors-headers/3.1.1/
released:
  __type: date
  value: 2019-08-13
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.1.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.1.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.1.1/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/django-cors-headers-3.2]]"
RELEASE_OF:
  - "[[Product/django-cors-headers]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.1.1/
    spec: Django 1.11, 2.0, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.1.1/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
---

django-cors-headers 3.1, latest patch 3.1.1, released 2019-08-13.
