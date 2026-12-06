---
type: Release
breaking: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True
breaking_source: https://docs.djangoproject.com/en/5.0/releases/5.0/#features-removed-in-5-0
cycle: "5.0"
eol:
  __type: date
  value: 2025-04-02
eol_source: https://endoflife.date/django
latest: 5.0.14
lts: false
name: django-5.0
needs:
  - asgiref<4,>=3.7.0
  - sqlparse>=0.3.1
product: django
registry_source: https://pypi.org/project/django/5.0.14/
released:
  __type: date
  value: 2023-12-04
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.8]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.9]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.2]]"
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
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    spec: MariaDB 10.4 and higher
    target: "[[Product/mariadb]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    spec: MySQL 8.0.11 and higher
    target: "[[Product/mysql]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    spec: PostgreSQL 12 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.0.14/
    spec: Python 3.10–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MariaDB 10.4 and higher, written when MariaDB 11.7 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.8]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 11.7 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.0]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 11.7 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.1]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 11.7 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.2]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 11.7 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.3]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 11.7 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.0]]"
  - declared: MariaDB 10.4 and higher, written when MariaDB 11.7 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.1]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.2 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.10]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.2 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.7]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.2 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.3]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.2 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.4]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.2 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.5]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.2 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.6]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.2 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.7]]"
  - declared: PostgreSQL 12 and higher, written when PostgreSQL 17 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - declared: PostgreSQL 12 and higher, written when PostgreSQL 17 was the newest
    source: https://docs.djangoproject.com/en/5.0/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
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

Django 5.0, latest patch 5.0.14, released 2023-12-04, end of life 2025-04-02. Breaking release: Django 5.0 removed the APIs deprecated in 4.0 and 4.1, and USE_TZ now defaults to True (https://docs.djangoproject.com/en/5.0/releases/5.0/#features-removed-in-5-0).
