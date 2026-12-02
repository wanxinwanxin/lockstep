---
type: Release
cycle: 2.3.7
latest: 2.3.7
lts: false
name: django-postgres-copy-2.3.7
product: django-postgres-copy
registry_source: https://pypi.org/project/django-postgres-copy/2.3.7/
released:
  __type: date
  value: 2018-07-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.7.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.7.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.9.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.9.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.9.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.9.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/psycopg2-2.9.9]]"
  - evidence: classifier
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/django-postgres-copy-2.4]]"
RELEASE_OF:
  - "[[Product/django-postgres-copy]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    spec: Django 1.11, 2.0, 2.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    spec: psycopg2 (source build) 2.7.4–2.9.13 (>=2.7.3)
    target: "[[Product/psycopg2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.0, 2.1
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-postgres-copy/2.3.7/
    target: "[[Release/python-3.9]]"
---

django-postgres-copy 2.3.7, latest patch 2.3.7, released 2018-07-26.
