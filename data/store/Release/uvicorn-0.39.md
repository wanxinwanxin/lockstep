---
type: Release
cycle: "0.39"
latest: 0.39.0
lts: false
name: uvicorn-0.39
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.39.0/
released:
  __type: date
  value: 2025-12-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.39.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.39.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.39.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.39.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.39.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.39.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/uvicorn-0.40]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.39.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/uvicorn/0.39.0/
    target: "[[Release/python-3.15]]"
---

Uvicorn 0.39, latest patch 0.39.0, released 2025-12-21.
