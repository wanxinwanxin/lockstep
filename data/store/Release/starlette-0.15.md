---
type: Release
cycle: "0.15"
latest: 0.15.0
lts: false
name: starlette-0.15
product: starlette
registry_source: https://pypi.org/project/starlette/0.15.0/
released:
  __type: date
  value: 2021-06-23
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/anyio-3.6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/anyio-3.7.1]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/starlette-0.16]]"
RELEASE_OF:
  - "[[Product/starlette]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.15.0/
    spec: anyio 3.6.2–3.7.1 (<4,>=3.0.0)
    target: "[[Product/anyio]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.15.0/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.15.0/
    target: "[[Release/python-3.15]]"
---

starlette 0.15, latest patch 0.15.0, released 2021-06-23.
