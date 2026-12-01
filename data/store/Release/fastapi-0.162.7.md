---
type: Release
cycle: 0.162.7
latest: 0.162.7
lts: false
name: fastapi-0.162.7
product: fastapi
registry_source: https://pypi.org/project/fastapi/0.162.7/
released:
  __type: date
  value: 2026-11-13
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/pydantic-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/pydantic-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/pydantic-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/pydantic-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/pydantic-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/pydantic-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.162.7/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/fastapi-0.163]]"
RELEASE_OF:
  - "[[Product/fastapi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.162.7/
    spec: pydantic 2.9–2.14 (>=2.9.0)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.162.7/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

FastAPI 0.162.7, latest patch 0.162.7, released 2026-11-13.
