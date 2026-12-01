---
type: Release
cycle: "3.0"
latest: 3.0.2
lts: false
name: django-cors-headers-3.0
product: django-cors-headers
registry_source: https://pypi.org/project/django-cors-headers/3.0.2/
released:
  __type: date
  value: 2019-05-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.0.2/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.0.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.0.2/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/django-cors-headers-3.1]]"
RELEASE_OF:
  - "[[Product/django-cors-headers]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.0.2/
    spec: Django 1.11, 2.0, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/3.0.2/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
---

django-cors-headers 3.0, latest patch 3.0.2, released 2019-05-10.
