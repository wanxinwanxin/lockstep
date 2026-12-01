---
type: Release
cycle: "2.11"
latest: 2.11.10
lts: false
name: pydantic-2.11
product: pydantic
registry_source: https://pypi.org/project/pydantic/2.11.10/
released:
  __type: date
  value: 2025-03-27
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.11.10/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.11.10/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.11.10/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.11.10/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.11.10/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pydantic-2.12]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.11.10/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pydantic/2.11.10/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pydantic/2.11.10/
    target: "[[Release/python-3.15]]"
---

pydantic 2.11, latest patch 2.11.10, released 2025-03-27.
