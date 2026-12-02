---
type: Release
cycle: "3.2"
latest: 3.2.1
lts: false
name: pytest-django-3.2
product: pytest-django
registry_source: https://pypi.org/project/pytest-django/3.2.1/
released:
  __type: date
  value: 2018-04-14
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-3.10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-3.2.5]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/pytest-django-3.3]]"
RELEASE_OF:
  - "[[Product/pytest-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.2.1/
    spec: Django 1.8, 1.9, 1.10, 1.11, 2.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-django/3.2.1/
    spec: pytest 3.2.5–3.10.1 (>=2.9)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-django/3.2.1/
    spec: Python 3.6
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-2.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/django-6.1]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-4]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-5]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-6.1.2]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-6.2.5]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=2.9, written when 3.x was the newest
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest-django/3.2.1/
    target: "[[Release/python-3.9]]"
---

pytest-django 3.2, latest patch 3.2.1, released 2018-04-14.
