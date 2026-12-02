---
type: Release
cycle: "4.5"
latest: 4.5.2
lts: false
name: pytest-django-4.5
product: pytest-django
registry_source: https://pypi.org/project/pytest-django/4.5.2/
released:
  __type: date
  value: 2021-12-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-6.1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-6.2.5]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-django-4.6]]"
RELEASE_OF:
  - "[[Product/pytest-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    spec: Django 2.2, 3.1, 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/4.5.2/
    spec: pytest 5–6.2.5 (>=5.4.0)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/4.5.2/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/django-6.1]]"
  - declared: pytest >=5.4.0, written when 6.x was the newest
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=5.4.0, written when 6.x was the newest
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=5.4.0, written when 6.x was the newest
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=5.4.0, written when 6.x was the newest
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=5.4.0, written when 6.x was the newest
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=5.4.0, written when 6.x was the newest
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-django/4.5.2/
    target: "[[Release/python-3.15]]"
---

pytest-django 4.5, latest patch 4.5.2, released 2021-12-01.
