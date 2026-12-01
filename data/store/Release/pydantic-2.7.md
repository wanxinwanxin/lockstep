---
type: Release
cycle: "2.7"
latest: 2.7.4
lts: false
name: pydantic-2.7
product: pydantic
registry_source: https://pypi.org/project/pydantic/2.7.4/
released:
  __type: date
  value: 2024-04-11
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pydantic-2.8]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.7.4/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pydantic/2.7.4/
    target: "[[Release/python-3.15]]"
---

pydantic 2.7, latest patch 2.7.4, released 2024-04-11.
