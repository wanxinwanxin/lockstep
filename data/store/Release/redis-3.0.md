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
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/redis/3.0.1/
    target: "[[Release/python-3.9]]"
---

redis-py 3.0, latest patch 3.0.1, released 2018-11-15.
