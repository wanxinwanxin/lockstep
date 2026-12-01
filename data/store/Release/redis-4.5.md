---
type: Release
cycle: "4.5"
latest: 4.5.5
lts: false
name: redis-4.5
product: redis
registry_source: https://pypi.org/project/redis/4.5.5/
released:
  __type: date
  value: 2023-02-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/redis-4.6]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/4.5.5/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/redis/4.5.5/
    target: "[[Release/python-3.15]]"
---

redis-py 4.5, latest patch 4.5.5, released 2023-02-07.
