---
type: Release
breaking: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField
breaking_source: https://docs.djangoproject.com/en/5.1/releases/5.1/#features-removed-in-5-1
cycle: "5.1"
eol:
  __type: date
  value: 2025-12-03
eol_source: https://endoflife.date/django
latest: 5.1.15
lts: false
name: django-5.1
needs:
  - asgiref<4,>=3.8.1
  - sqlparse>=0.3.1
product: django
registry_source: https://pypi.org/project/django/5.1.15/
released:
  __type: date
  value: 2024-08-07
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.8]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.9]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.8]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.5]]"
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
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    spec: MariaDB 10.5 and higher
    target: "[[Product/mariadb]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    spec: MySQL 8.0.11 and higher
    target: "[[Product/mysql]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    spec: PostgreSQL 13 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/5.1.15/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MariaDB 10.5 and higher, written when MariaDB 12.1 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.2]]"
  - declared: MariaDB 10.5 and higher, written when MariaDB 12.1 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.3]]"
  - declared: MariaDB 10.5 and higher, written when MariaDB 12.1 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.0]]"
  - declared: MariaDB 10.5 and higher, written when MariaDB 12.1 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.1]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.5 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.10]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.5 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.7]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.5 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.6]]"
  - declared: MySQL 8.0.11 and higher, written when MySQL 9.5 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.7]]"
  - declared: PostgreSQL 13 and higher, written when PostgreSQL 18 was the newest
    source: https://docs.djangoproject.com/en/5.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django/5.1.15/
    target: "[[Release/python-3.15]]"
---

Django 5.1, latest patch 5.1.15, released 2024-08-07, end of life 2025-12-03. Breaking release: Django 5.1 removed the APIs deprecated in 4.2, such as Meta.index_together, the length_is filter, BaseUserManager.make_random_password() and the PostgreSQL CICharField, CIEmailField and CITextField (https://docs.djangoproject.com/en/5.1/releases/5.1/#features-removed-in-5-1).
