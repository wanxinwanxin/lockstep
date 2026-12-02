---
type: Release
cycle: "7.0"
latest: 7.0.0
lts: false
name: django-redis-7.0
product: django-redis
registry_source: https://pypi.org/project/django-redis/7.0.0/
released:
  __type: date
  value: 2026-06-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-5.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-6.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-6.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-7.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-7.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/redis-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/typing-extensions-4.16]]"
RELEASE_OF:
  - "[[Product/django-redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-redis/7.0.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    spec: redis-py 4.0–8.2 (>=4.0.2)
    target: "[[Product/redis]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-redis/7.0.0/
    spec: typing-extensions 4.12–4.16 (>=4.12)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-redis/7.0.0/
    target: "[[Release/python-3.15]]"
---

django-redis 7.0, latest patch 7.0.0, released 2026-06-02.
