---
type: Release
cycle: "6"
latest: 6.4.0
lts: false
name: redis-6
product: redis
registry_source: https://pypi.org/project/redis/6.4.0/
released:
  __type: date
  value: 2025-04-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/6.4.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/6.4.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/6.4.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/6.4.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/6.4.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/redis-7]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/6.4.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
---

redis-py 6, latest patch 6.4.0, released 2025-04-30.
