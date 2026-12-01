---
type: Release
cycle: "4.3"
latest: 4.3.6
lts: false
name: redis-4.3
product: redis
registry_source: https://pypi.org/project/redis/4.3.6/
released:
  __type: date
  value: 2022-05-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.3.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.3.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.3.6/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.3.6/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.3.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.3.6/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/redis-4.4]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.3.6/
    spec: Python 3.6–3.11
    target: "[[Product/python]]"
---

redis-py 4.3, latest patch 4.3.6, released 2022-05-08.
