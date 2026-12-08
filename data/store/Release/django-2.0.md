---
type: Release
breaking: Django 2.0 drops Python 2 (1.11 is the last release that supports it), makes on_delete a required argument of ForeignKey and OneToOneField, and removed the APIs at the end of their deprecation cycle, such as django.forms.extras and assignment_tag
breaking_source: https://docs.djangoproject.com/en/2.0/releases/2.0/#features-removed-in-2-0
cycle: "2.0"
eol:
  __type: date
  value: 2019-04-01
eol_source: https://endoflife.date/django
latest: 2.0.13
lts: false
name: django-2.0
product: django
registry_source: https://pypi.org/project/django/2.0.13/
released:
  __type: date
  value: 2017-12-02
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-5.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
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
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/django-2.1]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    spec: MySQL 5.5 and higher
    target: "[[Product/mysql]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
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
    source: https://pypi.org/project/django/2.0.13/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/2.0.13/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.10]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.7]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.1]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.2]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.3]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.4]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.0]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.1]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.2]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.3]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.4]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.5]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.6]]"
  - declared: MySQL 5.5 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.7]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - declared: PostgreSQL 9.3 and higher, written when PostgreSQL 11 was the newest
    source: https://docs.djangoproject.com/en/2.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django/2.0.13/
    target: "[[Release/python-3.9]]"
---

Django 2.0, latest patch 2.0.13, released 2017-12-02, end of life 2019-04-01. Breaking release: Django 2.0 drops Python 2 (1.11 is the last release that supports it), makes on_delete a required argument of ForeignKey and OneToOneField, and removed the APIs at the end of their deprecation cycle, such as django.forms.extras and assignment_tag (https://docs.djangoproject.com/en/2.0/releases/2.0/#features-removed-in-2-0).
