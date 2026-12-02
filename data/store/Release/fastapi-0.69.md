---
type: Release
cycle: "0.69"
latest: 0.69.0
lts: false
name: fastapi-0.69
needs:
  - contextlib2>=21.6.0; python_version < "3.7"
product: fastapi
registry_source: https://pypi.org/project/fastapi/0.69.0/
released:
  __type: date
  value: 2021-10-07
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/pydantic-1.10.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/pydantic-1.10.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/pydantic-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/pydantic-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/pydantic-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/pydantic-1.9]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/starlette-0.15]]"
NEXT:
  - "[[Release/fastapi-0.70]]"
RELEASE_OF:
  - "[[Product/fastapi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    spec: pydantic 1.6–1.10.27 (!=1.7,!=1.7.1,!=1.7.2,!=1.7.3,!=1.8,!=1.8.1,<2.0.0,>=1.6.2)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.69.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.69.0/
    spec: starlette 0.15 (==0.15.0)
    target: "[[Product/starlette]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/fastapi/0.69.0/
    target: "[[Release/python-3.15]]"
---

FastAPI 0.69, latest patch 0.69.0, released 2021-10-07.
