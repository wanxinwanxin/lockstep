---
type: Release
cycle: "4.16"
latest: 4.16.0
lts: false
name: django-pgtrigger-4.16
product: django-pgtrigger
registry_source: https://pypi.org/project/django-pgtrigger/4.16.0/
released:
  __type: date
  value: 2025-11-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-pgtrigger-4.17]]"
RELEASE_OF:
  - "[[Product/django-pgtrigger]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-pgtrigger/4.16.0/
    target: "[[Release/python-3.15]]"
---

django-pgtrigger 4.16, latest patch 4.16.0, released 2025-11-30.
