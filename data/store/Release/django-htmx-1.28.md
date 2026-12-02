---
type: Release
cycle: "1.28"
latest: 1.28.0
lts: false
name: django-htmx-1.28
needs:
  - asgiref>=3.6
product: django-htmx
registry_source: https://pypi.org/project/django-htmx/1.28.0/
released:
  __type: date
  value: 2026-07-12
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-htmx-1.29]]"
RELEASE_OF:
  - "[[Product/django-htmx]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-htmx/1.28.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-htmx/1.28.0/
    target: "[[Release/python-3.15]]"
---

django-htmx 1.28, latest patch 1.28.0, released 2026-07-12.
