---
type: Release
breaking: Django 6.1 removed the APIs deprecated in 5.2, such as the all argument of staticfiles' finders.find() (use find_all)
breaking_source: https://docs.djangoproject.com/en/6.1/releases/6.1/#features-removed-in-6-1
cycle: "6.1"
eol:
  __type: date
  value: 2027-12-31
eol_source: https://endoflife.date/django
latest: 6.1.3
lts: false
name: django-6.1
needs:
  - asgiref>=3.9.1
  - sqlparse>=0.5.0
product: django
registry_source: https://pypi.org/project/django/6.1.3/
released:
  __type: date
  value: 2026-08-05
COMPATIBLE_WITH:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-10.11]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-11.8]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-12.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    target: "[[Release/mariadb-13.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.10]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-26.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-8.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.0]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.1]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.2]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.3]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.4]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.5]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.6]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    target: "[[Release/mysql-9.7]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-15]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-16]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-17]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-18]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#postgresql-notes
    target: "[[Release/postgresql-19]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.1.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.1.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.1.3/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.1.3/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/django]]"
REQUIRES:
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mariadb-notes
    spec: MariaDB 10.11 and higher
    target: "[[Product/mariadb]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes
    spec: MySQL 8.4 and higher
    target: "[[Product/mysql]]"
  - evidence: django-docs
    source: https://docs.djangoproject.com/en/6.1/ref/databases/#postgresql-notes
    spec: PostgreSQL 15 and higher
    target: "[[Product/postgresql]]"
  - evidence: classifier
    source: https://pypi.org/project/django/6.1.3/
    spec: Python 3.12–3.15
    target: "[[Product/python]]"
---

Django 6.1, latest patch 6.1.3, released 2026-08-05, end of life 2027-12-31. Breaking release: Django 6.1 removed the APIs deprecated in 5.2, such as the all argument of staticfiles' finders.find() (use find_all) (https://docs.djangoproject.com/en/6.1/releases/6.1/#features-removed-in-6-1).
