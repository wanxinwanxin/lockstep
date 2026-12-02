---
type: Release
cycle: "8.2"
latest: 8.2.0
lts: false
name: redis-8.2
needs:
  - async-timeout>=4.0.3; python_full_version < "3.11.3"
product: redis
registry_source: https://pypi.org/project/redis/8.2.0/
released:
  __type: date
  value: 2026-11-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/redis/8.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.2.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.2.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/8.2.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/redis/8.2.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

redis-py 8.2, latest patch 8.2.0, released 2026-11-23.
