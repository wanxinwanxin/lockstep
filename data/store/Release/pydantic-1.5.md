---
type: Release
cycle: "1.5"
latest: 1.5.1
lts: false
name: pydantic-1.5
needs:
  - dataclasses>=0.6; python_version < "3.7"
product: pydantic
registry_source: https://pypi.org/project/pydantic/1.5.1/
released:
  __type: date
  value: 2020-04-18
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.5.1/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.5.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.5.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pydantic-1.6]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.5.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

pydantic 1.5, latest patch 1.5.1, released 2020-04-18.
