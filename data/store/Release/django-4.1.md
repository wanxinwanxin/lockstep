---
type: Release
breaking: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument
breaking_source: https://docs.djangoproject.com/en/4.1/releases/4.1/#features-removed-in-4-1
cycle: "4.1"
eol:
  __type: date
  value: 2023-12-01
eol_source: https://endoflife.date/django
latest: 4.1.13
lts: false
name: django-4.1
needs:
  - asgiref<4,>=3.5.2
  - backports-zoneinfo; python_version < "3.9"
  - sqlparse>=0.2.2
product: django
registry_source: https://pypi.org/project/django/4.1.13/
released:
  __type: date
  value: 2022-08-03
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.8]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.9]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-5.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-4.2]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    spec: MariaDB 10.3 and higher
    target: "[[Product/mariadb]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    spec: MySQL 5.7 and higher
    target: "[[Product/mysql]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    spec: PostgreSQL 11 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/4.1.13/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.3]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.4]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.5]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.6]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.7]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.8]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.0]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.1]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.2]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.3]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.0]]"
  - declared: MariaDB 10.3 and higher, written when MariaDB 11.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.1]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.10]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.7]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.3]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.4]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.0]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.1]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.2]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.3]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.4]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.5]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.6]]"
  - declared: MySQL 5.7 and higher, written when MySQL 8.2 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.7]]"
  - declared: PostgreSQL 11 and higher, written when PostgreSQL 16 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - declared: PostgreSQL 11 and higher, written when PostgreSQL 16 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - declared: PostgreSQL 11 and higher, written when PostgreSQL 16 was the newest
    source: https://docs.djangoproject.com/en/4.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django/4.1.13/
    target: "[[Release/python-3.15]]"
---

Django 4.1, latest patch 4.1.13, released 2022-08-03, end of life 2023-12-01. Breaking release: Django 4.1 removed the APIs deprecated in 3.2, such as default_app_config, the MemcachedCache backend and EmailValidator's whitelist argument (https://docs.djangoproject.com/en/4.1/releases/4.1/#features-removed-in-4-1).
