---
type: Release
breaking: Django 3.1 removed the APIs deprecated in 2.2, such as django.utils.timezone.FixedOffset, QuerySetPaginator, the FILE_CHARSET setting and CachedStaticFilesStorage
breaking_source: https://docs.djangoproject.com/en/3.1/releases/3.1/#features-removed-in-3-1
cycle: "3.1"
eol:
  __type: date
  value: 2021-12-07
eol_source: https://endoflife.date/django
latest: 3.1.14
lts: false
name: django-3.1
needs:
  - asgiref<4,>=3.2.10
  - sqlparse>=0.2.2
product: django
registry_source: https://pypi.org/project/django/3.1.14/
released:
  __type: date
  value: 2020-08-04
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-5.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-12]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-13]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-14]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-9.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/django-3.2]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    spec: MariaDB 10.2 and higher
    target: "[[Product/mariadb]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    spec: MySQL 5.6 and higher
    target: "[[Product/mysql]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    spec: PostgreSQL 9.5 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/3.1.14/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django/3.1.14/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.10]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.11]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.7]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.8]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.9]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.0]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.1]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.2]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.3]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.4]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.5]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.6]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.7]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.8]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.0]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.1]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.2]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.3]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.0]]"
  - declared: MariaDB 10.2 and higher, written when MariaDB 10.6 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.1]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.10]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.7]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.1]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.2]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.3]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.4]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.0]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.1]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.2]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.3]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.4]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.5]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.6]]"
  - declared: MySQL 5.6 and higher, written when MySQL 8.0 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.7]]"
  - declared: PostgreSQL 9.5 and higher, written when PostgreSQL 14 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - declared: PostgreSQL 9.5 and higher, written when PostgreSQL 14 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - declared: PostgreSQL 9.5 and higher, written when PostgreSQL 14 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - declared: PostgreSQL 9.5 and higher, written when PostgreSQL 14 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - declared: PostgreSQL 9.5 and higher, written when PostgreSQL 14 was the newest
    source: https://docs.djangoproject.com/en/3.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django/3.1.14/
    target: "[[Release/python-3.15]]"
---

Django 3.1, latest patch 3.1.14, released 2020-08-04, end of life 2021-12-07. Breaking release: Django 3.1 removed the APIs deprecated in 2.2, such as django.utils.timezone.FixedOffset, QuerySetPaginator, the FILE_CHARSET setting and CachedStaticFilesStorage (https://docs.djangoproject.com/en/3.1/releases/3.1/#features-removed-in-3-1).
