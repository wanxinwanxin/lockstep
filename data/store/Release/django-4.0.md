---
type: Release
cycle: "4.0"
eol:
  __type: date
  value: 2023-04-01
eol_source: https://endoflife.date/django
latest: 4.0.10
lts: false
name: django-4.0
product: django
registry_source: https://pypi.org/project/django/4.0.10/
released:
  __type: date
  value: 2021-12-07
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-4.1]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.0/ref/databases/#postgresql-notes
    spec: PostgreSQL 10 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.0.10/
    spec: Python 3.8–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/python-3.15]]"
---

Django 4.0, latest patch 4.0.10, released 2021-12-07, end of life 2023-04-01.
