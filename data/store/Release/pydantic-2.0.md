---
type: Release
breaking: |-
  pydantic 2 changed its API: validators, Config, .dict() and .json() work differently
breaking_source: https://docs.pydantic.dev/latest/migration/
cycle: "2.0"
latest: 2.0.3
lts: false
name: pydantic-2.0
product: pydantic
registry_source: https://pypi.org/project/pydantic/2.0.3/
released:
  __type: date
  value: 2023-06-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pydantic-2.1]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.0.3/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic/2.0.3/
    target: "[[Release/python-3.15]]"
---

pydantic 2.0, latest patch 2.0.3, released 2023-06-30. Breaking release: pydantic 2 changed its API: validators, Config, .dict() and .json() work differently (https://docs.pydantic.dev/latest/migration/).
