---
type: Release
cycle: "1.0"
latest: "1.0"
lts: false
name: pydantic-1.0
needs:
  - dataclasses>=0.6; python_version < "3.7"
product: pydantic
registry_source: https://pypi.org/project/pydantic/1.0/
released:
  __type: date
  value: 2019-10-23
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.0/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.0/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/pydantic-1.1]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
---

pydantic 1.0, latest patch 1.0, released 2019-10-23.
