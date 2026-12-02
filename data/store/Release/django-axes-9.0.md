---
type: Release
cycle: "9.0"
latest: 9.0.0
lts: false
name: django-axes-9.0
needs:
  - asgiref>=3.6.0
product: django-axes
registry_source: https://pypi.org/project/django-axes/9.0.0/
released:
  __type: date
  value: 2026-10-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-axes-9.1]]"
RELEASE_OF:
  - "[[Product/django-axes]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/9.0.0/
    spec: Python 3.11–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-axes/9.0.0/
    target: "[[Release/python-3.15]]"
---

django-axes 9.0, latest patch 9.0.0, released 2026-10-30.
