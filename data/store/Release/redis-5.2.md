---
type: Release
cycle: "5.2"
latest: 5.2.1
lts: false
name: redis-5.2
needs:
  - async-timeout>=4.0.3; python_full_version < "3.11.3"
product: redis
registry_source: https://pypi.org/project/redis/5.2.1/
released:
  __type: date
  value: 2024-10-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/redis-5.3]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/5.2.1/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/redis/5.2.1/
    target: "[[Release/python-3.15]]"
---

redis-py 5.2, latest patch 5.2.1, released 2024-10-24.
