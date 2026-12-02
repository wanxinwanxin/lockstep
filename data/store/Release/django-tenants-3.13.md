---
type: Release
cycle: "3.13"
latest: 3.13.0
lts: false
name: django-tenants-3.13
product: django-tenants
registry_source: https://pypi.org/project/django-tenants/3.13.0/
released:
  __type: date
  value: 2026-08-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/django-tenants-3.14]]"
RELEASE_OF:
  - "[[Product/django-tenants]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    spec: Django 4.2, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-tenants/3.13.0/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-tenants/3.13.0/
    target: "[[Release/python-3.15]]"
---

django-tenants 3.13, latest patch 3.13.0, released 2026-08-04.
