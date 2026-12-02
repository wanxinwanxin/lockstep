---
type: Release
cycle: "1.3"
latest: "1.3"
lts: false
name: pydantic-1.3
needs:
  - dataclasses>=0.6; python_version < "3.7"
product: pydantic
registry_source: https://pypi.org/project/pydantic/1.3/
released:
  __type: date
  value: 2019-12-21
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.3/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.3/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.3/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pydantic-1.4]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.3/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

pydantic 1.3, latest patch 1.3, released 2019-12-21.
