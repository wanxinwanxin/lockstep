---
type: Release
cycle: "2.2"
eol:
  __type: date
  value: 2022-04-11
eol_source: https://endoflife.date/django
latest: 2.2.28
lts: true
name: django-2.2
product: django
registry_source: https://pypi.org/project/django/2.2.28/
released:
  __type: date
  value: 2019-04-01
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/2.2.28/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/2.2.28/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django/2.2.28/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django/2.2.28/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-3.0]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.2/ref/databases/#postgresql-notes
    spec: PostgreSQL 9.4 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/2.2.28/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

Django 2.2 (LTS), latest patch 2.2.28, released 2019-04-01, end of life 2022-04-11.
