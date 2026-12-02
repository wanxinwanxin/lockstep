---
type: Release
cycle: "6.0"
latest: 6.0.0
lts: false
name: django-redis-6.0
product: django-redis
registry_source: https://pypi.org/project/django-redis/6.0.0/
released:
  __type: date
  value: 2025-06-17
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-5.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-6.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-6.4]]"
NEXT:
  - "[[Release/django-redis-7.0]]"
RELEASE_OF:
  - "[[Product/django-redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/6.0.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/6.0.0/
    spec: redis-py 4.0–6.4 (>=4.0.2)
    target: "[[Product/redis]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/python-3.15]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-7.0]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-7.1]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-7.2]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-7.3]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-7.4]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-8.0]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-8.1]]"
  - declared: redis-py >=4.0.2, written when 6.x was the newest
    source: https://pypi.org/project/django-redis/6.0.0/
    target: "[[Release/redis-8.2]]"
---

django-redis 6.0, latest patch 6.0.0, released 2025-06-17.
