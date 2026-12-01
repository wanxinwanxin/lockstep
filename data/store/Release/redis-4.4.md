---
type: Release
cycle: "4.4"
latest: 4.4.4
lts: false
name: redis-4.4
product: redis
registry_source: https://pypi.org/project/redis/4.4.4/
released:
  __type: date
  value: 2022-12-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/redis-4.5]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.4.4/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.4.4/
    target: "[[Release/python-3.15]]"
---

redis-py 4.4, latest patch 4.4.4, released 2022-12-04.
