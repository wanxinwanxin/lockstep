---
type: Release
cycle: "4.2"
latest: 4.2.2
lts: false
name: redis-4.2
needs:
  - async-timeout>=4.0.2
  - deprecated>=1.2.3
product: redis
registry_source: https://pypi.org/project/redis/4.2.2/
released:
  __type: date
  value: 2022-03-23
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-21]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/redis-4.3]]"
RELEASE_OF:
  - "[[Product/redis]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    spec: importlib-metadata 1.0.0–4.13.0 (>=1.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    spec: packaging 20–21 (>=20.4)
    target: "[[Product/packaging]]"
  - evidence: classifier
    source: https://pypi.org/project/redis/4.2.2/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/redis/4.2.2/
    spec: typing-extensions 3.6–4.16 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=1.0, written when 4.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-22]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-23]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-24.0]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-24.2]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-25]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging >=20.4, written when 21.x was the newest
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/packaging-26.4]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/redis/4.2.2/
    target: "[[Release/python-3.15]]"
---

redis-py 4.2, latest patch 4.2.2, released 2022-03-23.
