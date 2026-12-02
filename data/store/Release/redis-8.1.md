---
type: Release
cycle: "8.1"
latest: 8.1.0
lts: false
name: redis-8.1
needs:
  - async-timeout>=4.0.3; python_full_version < "3.11.3"
product: redis
registry_source: https://pypi.org/project/redis/8.1.0/
released:
  __type: date
  value: 2026-07-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/8.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.1.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.1.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/redis-8.2]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/8.1.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/redis/8.1.0/
    target: "[[Release/python-3.15]]"
---

redis-py 8.1, latest patch 8.1.0, released 2026-07-30.
