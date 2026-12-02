---
type: Release
cycle: "1.6"
latest: 1.6.2
lts: false
name: pydantic-1.6
needs:
  - dataclasses>=0.6; python_version < "3.7"
product: pydantic
registry_source: https://pypi.org/project/pydantic/1.6.2/
released:
  __type: date
  value: 2020-07-11
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.6.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.6.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.6.2/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pydantic-1.7]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.6.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

pydantic 1.6, latest patch 1.6.2, released 2020-07-11.
