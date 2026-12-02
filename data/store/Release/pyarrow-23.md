---
type: Release
cycle: "23"
latest: 23.0.1
lts: false
name: pyarrow-23
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/23.0.1/
released:
  __type: date
  value: 2026-01-18
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/23.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/23.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/23.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/23.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/23.0.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/pyarrow-24]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/23.0.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
---

pyarrow 23, latest patch 23.0.1, released 2026-01-18.
