---
type: Release
cycle: "3.4"
latest: 3.4.1
lts: false
name: redis-3.4
product: redis
registry_source: https://pypi.org/project/redis/3.4.1/
released:
  __type: date
  value: 2020-01-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.4.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/3.4.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/3.4.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/redis-3.5]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.4.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

redis-py 3.4, latest patch 3.4.1, released 2020-01-31.
