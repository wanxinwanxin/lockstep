---
type: Release
cycle: "0.33"
latest: 0.33.0
lts: false
name: uvicorn-0.33
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.33.0/
released:
  __type: date
  value: 2024-12-14
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/uvicorn-0.34]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.33.0/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/uvicorn/0.33.0/
    target: "[[Release/python-3.15]]"
---

Uvicorn 0.33, latest patch 0.33.0, released 2024-12-14.
