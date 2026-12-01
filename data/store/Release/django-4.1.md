---
type: Release
cycle: "4.1"
eol:
  __type: date
  value: 2023-12-01
eol_source: https://endoflife.date/django
latest: 4.1.13
lts: false
name: django-4.1
product: django
registry_source: https://pypi.org/project/django/4.1.13/
released:
  __type: date
  value: 2022-08-03
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-4.2]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    spec: PostgreSQL 11 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.15]]"
---

Django 4.1, latest patch 4.1.13, released 2022-08-03, end of life 2023-12-01.
