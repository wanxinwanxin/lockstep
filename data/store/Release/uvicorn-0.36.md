---
type: Release
cycle: "0.36"
latest: 0.36.1
lts: false
name: uvicorn-0.36
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.36.1/
released:
  __type: date
  value: 2025-09-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.36.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.36.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.36.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.36.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.36.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/uvicorn-0.37]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.36.1/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/uvicorn/0.36.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/uvicorn/0.36.1/
    target: "[[Release/python-3.15]]"
---

Uvicorn 0.36, latest patch 0.36.1, released 2025-09-20.
