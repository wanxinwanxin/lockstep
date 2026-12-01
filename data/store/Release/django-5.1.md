---
type: Release
cycle: "5.1"
eol:
  __type: date
  value: 2025-12-03
eol_source: https://endoflife.date/django
latest: 5.1.15
lts: false
name: django-5.1
product: django
registry_source: https://pypi.org/project/django/5.1.15/
released:
  __type: date
  value: 2024-08-07
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/django-5.2]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    spec: PostgreSQL 13 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.1.15/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.15]]"
---

Django 5.1, latest patch 5.1.15, released 2024-08-07, end of life 2025-12-03.
