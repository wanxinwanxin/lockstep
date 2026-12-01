---
type: Release
cycle: "0.20"
latest: 0.20.0
lts: false
name: uvicorn-0.20
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.20.0/
released:
  __type: date
  value: 2022-11-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/uvicorn-0.21]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.20.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.20.0/
    target: "[[Release/python-3.15]]"
---

Uvicorn 0.20, latest patch 0.20.0, released 2022-11-20.
