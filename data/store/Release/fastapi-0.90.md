---
type: Release
cycle: "0.90"
latest: 0.90.1
lts: false
name: fastapi-0.90
product: fastapi
registry_source: https://pypi.org/project/fastapi/0.90.1/
released:
  __type: date
  value: 2023-02-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/pydantic-1.10.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/pydantic-1.10.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/pydantic-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/pydantic-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/pydantic-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/pydantic-1.9]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/starlette-0.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/starlette-0.23]]"
NEXT:
  - "[[Release/fastapi-0.91]]"
RELEASE_OF:
  - "[[Product/fastapi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    spec: pydantic 1.6–1.10.27 (!=1.7,!=1.7.1,!=1.7.2,!=1.7.3,!=1.8,!=1.8.1,<2.0.0,>=1.6.2)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.90.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.90.1/
    spec: starlette 0.22–0.23 (<0.24.0,>=0.22.0)
    target: "[[Product/starlette]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/fastapi/0.90.1/
    target: "[[Release/python-3.15]]"
---

FastAPI 0.90, latest patch 0.90.1, released 2023-02-08.
