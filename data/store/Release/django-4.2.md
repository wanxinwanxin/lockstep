---
type: Release
cycle: "4.2"
eol:
  __type: date
  value: 2026-04-07
eol_source: https://endoflife.date/django
latest: 4.2.30
lts: true
name: django-4.2
needs:
  - asgiref<4,>=3.6.0
  - backports-zoneinfo; python_version < "3.9"
  - sqlparse>=0.3.1
product: django
registry_source: https://pypi.org/project/django/4.2.30/
released:
  __type: date
  value: 2023-04-03
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.8]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.9]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.8]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-5.0]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    spec: MariaDB 10.4 and higher
    target: "[[Product/mariadb]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    spec: MySQL 8 and higher
    target: "[[Product/mysql]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    spec: PostgreSQL 12 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.2.30/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MariaDB 10.4 and higher, written when MariaDB 12.2 was the newest
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.3]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 12.2 was the newest
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.0]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 12.2 was the newest
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.1]]"
  - declared: MySQL 8 and higher, written when MySQL 9.6 was the newest
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.10]]"
  - declared: MySQL 8 and higher, written when MySQL 9.6 was the newest
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.7]]"
  - declared: MySQL 8 and higher, written when MySQL 9.6 was the newest
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.7]]"
  - declared: PostgreSQL 12 and higher, written when PostgreSQL 18 was the newest
    source: https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django/4.2.30/
    target: "[[Release/python-3.15]]"
---

Django 4.2 (LTS), latest patch 4.2.30, released 2023-04-03, end of life 2026-04-07.
