---
type: Release
cycle: "3.1"
eol:
  __type: date
  value: 2021-12-07
eol_source: https://endoflife.date/django
latest: 3.1.14
lts: false
name: django-3.1
product: django
registry_source: https://pypi.org/project/django/3.1.14/
released:
  __type: date
  value: 2020-08-04
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-9.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-3.2]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    spec: PostgreSQL 9.5 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.15]]"
---

Django 3.1, latest patch 3.1.14, released 2020-08-04, end of life 2021-12-07.
