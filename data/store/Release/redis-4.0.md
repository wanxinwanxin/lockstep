---
type: Release
cycle: "4.0"
latest: 4.0.2
lts: false
name: redis-4.0
product: redis
registry_source: https://pypi.org/project/redis/4.0.2/
released:
  __type: date
  value: 2021-11-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.0.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.0.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.0.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.0.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.0.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/redis-4.1]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.0.2/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
---

redis-py 4.0, latest patch 4.0.2, released 2021-11-15.
