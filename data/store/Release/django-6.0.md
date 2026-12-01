---
type: Release
cycle: "6.0"
eol:
  __type: date
  value: 2027-04-30
eol_source: https://endoflife.date/django
latest: 6.0.10
lts: false
name: django-6.0
product: django
registry_source: https://pypi.org/project/django/6.0.10/
released:
  __type: date
  value: 2025-12-03
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.0.10/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.0.10/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.0.10/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-6.1]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.0/ref/databases/#postgresql-notes
    spec: PostgreSQL 14 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.0.10/
    spec: Python 3.12–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.12, 3.13, 3.14
    source: https://pypi.org/project/django/6.0.10/
    target: "[[Release/python-3.15]]"
---

Django 6.0, latest patch 6.0.10, released 2025-12-03, end of life 2027-04-30.
