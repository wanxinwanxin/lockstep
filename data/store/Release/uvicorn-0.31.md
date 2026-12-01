---
type: Release
cycle: "0.31"
latest: 0.31.1
lts: false
name: uvicorn-0.31
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.31.1/
released:
  __type: date
  value: 2024-09-27
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/uvicorn-0.32]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.31.1/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/uvicorn/0.31.1/
    target: "[[Release/python-3.15]]"
---

Uvicorn 0.31, latest patch 0.31.1, released 2024-09-27.
