---
type: Release
cycle: "9.1"
latest: 9.1.0
lts: false
name: django-axes-9.1
needs:
  - asgiref>=3.6.0
product: django-axes
registry_source: https://pypi.org/project/django-axes/9.1.0/
released:
  __type: date
  value: 2026-11-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/django-axes]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.1.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

django-axes 9.1, latest patch 9.1.0, released 2026-11-22.
