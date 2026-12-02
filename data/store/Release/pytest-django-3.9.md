---
type: Release
cycle: "3.9"
latest: 3.9.0
lts: false
name: pytest-django-3.9
needs:
  - pathlib2; python_version < "3.4"
product: pytest-django
registry_source: https://pypi.org/project/pytest-django/3.9.0/
released:
  __type: date
  value: 2020-03-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-3.10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-5]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pytest-django-3.10]]"
RELEASE_OF:
  - "[[Product/pytest-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    spec: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/3.9.0/
    spec: pytest 3.10.1–5 (>=3.6)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.9.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/django-6.1]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-6.1.2]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-6.2.5]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-django/3.9.0/
    target: "[[Release/python-3.9]]"
---

pytest-django 3.9, latest patch 3.9.0, released 2020-03-31.
