---
type: Release
cycle: "0.19"
latest: 0.19.0
lts: false
name: uvicorn-0.19
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.19.0/
released:
  __type: date
  value: 2022-10-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/uvicorn-0.20]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.19.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/uvicorn/0.19.0/
    target: "[[Release/python-3.15]]"
---

Uvicorn 0.19, latest patch 0.19.0, released 2022-10-19.
