---
type: Release
cycle: "3.1"
latest: 3.1.0
lts: false
name: redis-3.1
product: redis
registry_source: https://pypi.org/project/redis/3.1.0/
released:
  __type: date
  value: 2019-01-29
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.1.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/3.1.0/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/redis-3.2]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.1.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
---

redis-py 3.1, latest patch 3.1.0, released 2019-01-29.
