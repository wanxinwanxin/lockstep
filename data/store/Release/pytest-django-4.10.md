---
type: Release
cycle: "4.10"
latest: 4.10.0
lts: false
name: pytest-django-4.10
product: pytest-django
registry_source: https://pypi.org/project/pytest-django/4.10.0/
released:
  __type: date
  value: 2025-02-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/django-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/pytest-7.0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/pytest-7.4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/pytest-8.2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/pytest-8.3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/pytest-8.4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-django-4.11]]"
RELEASE_OF:
  - "[[Product/pytest-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    spec: Django 4.2, 5.0, 5.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.10.0/
    spec: pytest 7.0.1–8.4.2 (>=7.0.0)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.10.0/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/django-6.1]]"
  - declared: pytest >=7.0.0, written when 8.x was the newest
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pytest-django/4.10.0/
    target: "[[Release/python-3.15]]"
---

pytest-django 4.10, latest patch 4.10.0, released 2025-02-10.
