---
type: Release
cycle: "3.3"
latest: 3.3.11
lts: false
name: redis-3.3
product: redis
registry_source: https://pypi.org/project/redis/3.3.11/
released:
  __type: date
  value: 2019-07-28
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/redis-3.4]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/3.3.11/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/redis/3.3.11/
    target: "[[Release/python-3.9]]"
---

redis-py 3.3, latest patch 3.3.11, released 2019-07-28.
