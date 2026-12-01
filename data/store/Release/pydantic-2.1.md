---
type: Release
cycle: "2.1"
latest: 2.1.1
lts: false
name: pydantic-2.1
product: pydantic
registry_source: https://pypi.org/project/pydantic/2.1.1/
released:
  __type: date
  value: 2023-07-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pydantic-2.2]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.1.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.1.1/
    target: "[[Release/python-3.15]]"
---

pydantic 2.1, latest patch 2.1.1, released 2023-07-25.
