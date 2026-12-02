---
type: Release
cycle: "5.2"
latest: 5.2.0
lts: false
name: django-redis-5.2
product: django-redis
registry_source: https://pypi.org/project/django-redis/5.2.0/
released:
  __type: date
  value: 2021-12-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-4.6]]"
NEXT:
  - "[[Release/django-redis-5.3]]"
RELEASE_OF:
  - "[[Product/django-redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    spec: Django 2.2, 3.1, 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/5.2.0/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/5.2.0/
    spec: redis-py 3.0–4.6 (!=4.0.0,!=4.0.1,>=3)
    target: "[[Product/redis]]"
UNDECLARED:
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/python-3.15]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-5.0]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-5.1]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-5.2]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-5.3]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-6.0]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-6.1]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-6.2]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-6.3]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-6.4]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-7.0]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-7.1]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-7.2]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-7.3]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-7.4]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-8.0]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-8.1]]"
  - declared: redis-py !=4.0.0,!=4.0.1,>=3, written when 4.x was the newest
    source: https://pypi.org/project/django-redis/5.2.0/
    target: "[[Release/redis-8.2]]"
---

django-redis 5.2, latest patch 5.2.0, released 2021-12-22.
