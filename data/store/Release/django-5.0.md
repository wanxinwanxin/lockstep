---
type: Release
cycle: "5.0"
eol:
  __type: date
  value: 2025-04-02
eol_source: https://endoflife.date/django
latest: 5.0.14
lts: false
name: django-5.0
product: django
registry_source: https://pypi.org/project/django/5.0.14/
released:
  __type: date
  value: 2023-12-04
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/python-3.12]]"
NEXT:
  - "[[Release/django-5.1]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    spec: PostgreSQL 12 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.0.14/
    spec: Python 3.10–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.10, 3.11, 3.12
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12
    source: https://pypi.org/project/django/5.0.14/
    target: "[[Release/python-3.15]]"
---

Django 5.0, latest patch 5.0.14, released 2023-12-04, end of life 2025-04-02.
