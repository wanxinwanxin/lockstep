---
type: Release
cycle: "8.3"
latest: 8.3.1
lts: false
name: django-axes-8.3
needs:
  - asgiref>=3.6.0
product: django-axes
registry_source: https://pypi.org/project/django-axes/8.3.1/
released:
  __type: date
  value: 2026-02-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-axes-9.0]]"
RELEASE_OF:
  - "[[Product/django-axes]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    spec: Django 4.2, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/8.3.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.2, 6.0
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-axes/8.3.1/
    target: "[[Release/python-3.15]]"
---

django-axes 8.3, latest patch 8.3.1, released 2026-02-09.
