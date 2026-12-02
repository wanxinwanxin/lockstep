---
type: Release
cycle: "65.20"
latest: 65.20.1
lts: false
name: django-allauth-65.20
needs:
  - asgiref>=3.8.1
product: django-allauth
registry_source: https://pypi.org/project/django-allauth/65.20.1/
released:
  __type: date
  value: 2026-10-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-allauth-65.21]]"
RELEASE_OF:
  - "[[Product/django-allauth]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/65.20.1/
    spec: Python 3.11–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-allauth/65.20.1/
    target: "[[Release/python-3.15]]"
---

django-allauth 65.20, latest patch 65.20.1, released 2026-10-16.
