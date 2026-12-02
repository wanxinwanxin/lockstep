---
type: Release
cycle: "4.9"
latest: 4.9.1
lts: false
name: django-redis-4.9
product: django-redis
registry_source: https://pypi.org/project/django-redis/4.9.1/
released:
  __type: date
  value: 2018-03-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/django-redis-4.10]]"
RELEASE_OF:
  - "[[Product/django-redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/4.9.1/
    spec: Django 1.11, 2.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/4.9.1/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/4.9.1/
    spec: redis-py none (<3.0.0,>=2.10.0)
    target: "[[Product/redis]]"
UNDECLARED:
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-2.1]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.0
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-redis/4.9.1/
    target: "[[Release/python-3.9]]"
---

django-redis 4.9, latest patch 4.9.1, released 2018-03-01.
