---
type: Release
cycle: "5.3"
latest: 5.3.1
lts: false
name: redis-5.3
needs:
  - async-timeout>=4.0.3; python_full_version < "3.11.3"
product: redis
registry_source: https://pypi.org/project/redis/5.3.1/
released:
  __type: date
  value: 2025-04-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/pyjwt-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/pyjwt-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/pyjwt-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/pyjwt-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/pyjwt-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/pyjwt-2.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/pyjwt-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/redis-6.0]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/redis/5.3.1/
    spec: PyJWT 2.9–2.15 (>=2.9.0)
    target: "[[Product/pyjwt]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/5.3.1/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/redis/5.3.1/
    target: "[[Release/python-3.15]]"
---

redis-py 5.3, latest patch 5.3.1, released 2025-04-30.
