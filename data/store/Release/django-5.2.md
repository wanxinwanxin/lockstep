---
type: Release
cycle: "5.2"
eol:
  __type: date
  value: 2028-04-30
eol_source: https://endoflife.date/django
latest: 5.2.19
lts: true
name: django-5.2
product: django
registry_source: https://pypi.org/project/django/5.2.19/
released:
  __type: date
  value: 2025-04-02
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.2.19/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.2.19/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.2.19/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.2.19/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.2.19/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-6.0]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.2/ref/databases/#postgresql-notes
    spec: PostgreSQL 14 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.2.19/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django/5.2.19/
    target: "[[Release/python-3.15]]"
---

Django 5.2 (LTS), latest patch 5.2.19, released 2025-04-02, end of life 2028-04-30.
