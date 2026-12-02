---
type: Release
cycle: "3.9"
latest: 3.9.0
lts: false
name: django-tenants-3.9
product: django-tenants
registry_source: https://pypi.org/project/django-tenants/3.9.0/
released:
  __type: date
  value: 2025-09-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-tenants-3.10]]"
RELEASE_OF:
  - "[[Product/django-tenants]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.9.0/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-tenants/3.9.0/
    target: "[[Release/python-3.15]]"
---

django-tenants 3.9, latest patch 3.9.0, released 2025-09-05.
