---
type: Release
cycle: "7.2"
latest: "7.2"
lts: false
name: django-cacheops-7.2
needs:
  - funcy>=1.8
product: django-cacheops
registry_source: https://pypi.org/project/django-cacheops/7.2/
released:
  __type: date
  value: 2025-04-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-5.3]]"
RELEASE_OF:
  - "[[Product/django-cacheops]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    spec: Django 3.2, 4.0, 4.1, 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/7.2/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/7.2/
    spec: redis-py 3.0–5.3 (>=3.0.0)
    target: "[[Product/redis]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/python-3.15]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-6.0]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-6.1]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-6.2]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-6.3]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-6.4]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-7.0]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-7.1]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-7.2]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-7.3]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-7.4]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-8.0]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-8.1]]"
  - declared: redis-py >=3.0.0, written when 5.x was the newest
    source: https://pypi.org/project/django-cacheops/7.2/
    target: "[[Release/redis-8.2]]"
---

django-cacheops 7.2, latest patch 7.2, released 2025-04-20.
