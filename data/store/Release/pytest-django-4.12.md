---
type: Release
cycle: "4.12"
latest: 4.12.0
lts: false
name: pytest-django-4.12
product: pytest-django
registry_source: https://pypi.org/project/pytest-django/4.12.0/
released:
  __type: date
  value: 2026-02-14
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/django-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/pytest-7.0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/pytest-7.4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/pytest-8.2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/pytest-8.3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/pytest-8.4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/pytest-9]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/pytest-django-4.13]]"
RELEASE_OF:
  - "[[Product/pytest-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    spec: Django 4.2, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.12.0/
    spec: pytest 7.0.1–9 (>=7.0.0)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.12.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2, 6.0
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pytest-django/4.12.0/
    target: "[[Release/python-3.15]]"
---

pytest-django 4.12, latest patch 4.12.0, released 2026-02-14.
