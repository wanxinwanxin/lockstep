---
type: Release
cycle: "0.128"
latest: 0.128.8
lts: false
name: fastapi-0.128
product: fastapi
registry_source: https://pypi.org/project/fastapi/0.128.8/
released:
  __type: date
  value: 2025-12-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/pydantic-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/fastapi-0.129]]"
RELEASE_OF:
  - "[[Product/fastapi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.128.8/
    spec: pydantic 2.7–2.14 (>=2.7.0)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.128.8/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/fastapi/0.128.8/
    target: "[[Release/python-3.15]]"
---

FastAPI 0.128, latest patch 0.128.8, released 2025-12-27.
