---
type: Release
cycle: "0.45"
latest: 0.45.0
lts: false
name: uvicorn-0.45
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.45.0/
released:
  __type: date
  value: 2026-04-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.45.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.45.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.45.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.45.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.45.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/uvicorn-0.46]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.45.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/uvicorn/0.45.0/
    target: "[[Release/python-3.15]]"
---

Uvicorn 0.45, latest patch 0.45.0, released 2026-04-21.
