---
type: Release
cycle: "1.11"
eol:
  __type: date
  value: 2020-04-01
eol_source: https://endoflife.date/django
latest: 1.11.29
lts: true
name: django-1.11
product: django
registry_source: https://pypi.org/project/django/1.11.29/
released:
  __type: date
  value: 2017-04-04
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-9.6]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-2.7.4]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-2.7.7]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-2.8]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-binary-2.7.4]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-binary-2.7.7]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-binary-2.8.4]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    target: "[[Release/psycopg2-binary-2.8.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/django-2.0]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    spec: PostgreSQL 9.3 and higher
    target: "[[Product/postgresql]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    spec: psycopg2 (source build) 2.7.4–2.8 (psycopg2 2.9 breaks Django's UTC check; Django 3.1 is the first release for psycopg2 (source build) 2.9)
    target: "[[Product/psycopg2]]"
  - evidence: issue-tracker
    source: https://code.djangoproject.com/ticket/32856
    spec: psycopg2-binary 2.7.4–2.8.6 (psycopg2 2.9 breaks Django's UTC check; Django 3.1 is the first release for psycopg2-binary 2.9)
    target: "[[Product/psycopg2-binary]]"
  - evidence: classifier
    source: https://pypi.org/project/django/1.11.29/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/1.11.29/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 12 was the newest
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 12 was the newest
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 12 was the newest
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 12 was the newest
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 12 was the newest
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 12 was the newest
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 12 was the newest
    source: https://docs.djangoproject.com/en/1.11/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/1.11.29/
    target: "[[Release/python-3.9]]"
---

Django 1.11 (LTS), latest patch 1.11.29, released 2017-04-04, end of life 2020-04-01.
