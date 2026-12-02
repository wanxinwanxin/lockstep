---
type: Release
cycle: "4.0"
latest: 4.0.7
lts: false
name: django-cacheops-4.0
needs:
  - funcy<2.0,>=1.8
product: django-cacheops
registry_source: https://pypi.org/project/django-cacheops/4.0.7/
released:
  __type: date
  value: 2017-09-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/django-cacheops-4.1]]"
RELEASE_OF:
  - "[[Product/django-cacheops]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/4.0.7/
    spec: Django 1.8, 1.9, 1.10, 1.11, 2.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cacheops/4.0.7/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    spec: redis-py none (>=2.9.1)
    target: "[[Product/redis]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-cacheops/4.0.7/
    spec: six 1.11–1.17 (>=1.4.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-2.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/python-3.9]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-3.0]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-3.1]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-3.2]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-3.3]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-3.4]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-3.5]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-4.0]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-4.1]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-4.2]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-4.3]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-4.4]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-4.5]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-4.6]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-5.0]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-5.1]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-5.2]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-5.3]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-6.0]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-6.1]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-6.2]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-6.3]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-6.4]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-7.0]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-7.1]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-7.2]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-7.3]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-7.4]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-8.0]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-8.1]]"
  - declared: redis-py >=2.9.1, written when 2.x was the newest
    source: https://pypi.org/project/django-cacheops/4.0.7/
    target: "[[Release/redis-8.2]]"
---

django-cacheops 4.0, latest patch 4.0.7, released 2017-09-16.
