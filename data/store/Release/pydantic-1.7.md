---
type: Release
cycle: "1.7"
latest: 1.7.4
lts: false
name: pydantic-1.7
needs:
  - dataclasses>=0.6; python_version < "3.7"
product: pydantic
registry_source: https://pypi.org/project/pydantic/1.7.4/
released:
  __type: date
  value: 2020-10-26
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.7.4/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.7.4/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.7.4/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.7.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pydantic-1.8]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.7.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

pydantic 1.7, latest patch 1.7.4, released 2020-10-26.
