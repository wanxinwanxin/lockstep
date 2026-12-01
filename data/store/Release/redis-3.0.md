---
type: Release
cycle: "3.0"
latest: 3.0.1
lts: false
name: redis-3.0
product: redis
registry_source: https://pypi.org/project/redis/3.0.1/
released:
  __type: date
  value: 2018-11-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/redis-3.1]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.0.1/
    spec: Python 3.6
    target: "[[Product/python]]"
---

redis-py 3.0, latest patch 3.0.1, released 2018-11-15.
