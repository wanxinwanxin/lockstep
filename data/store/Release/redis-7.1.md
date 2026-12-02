---
type: Release
cycle: "7.1"
latest: 7.1.1
lts: false
name: redis-7.1
needs:
  - async-timeout>=4.0.3; python_full_version < "3.11.3"
product: redis
registry_source: https://pypi.org/project/redis/7.1.1/
released:
  __type: date
  value: 2025-11-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/7.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/7.1.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/7.1.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/7.1.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/7.1.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/redis-7.2]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/7.1.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/redis/7.1.1/
    target: "[[Release/python-3.15]]"
---

redis-py 7.1, latest patch 7.1.1, released 2025-11-19.
