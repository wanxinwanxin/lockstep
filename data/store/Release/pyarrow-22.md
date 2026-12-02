---
type: Release
cycle: "22"
latest: 22.0.0
lts: false
name: pyarrow-22
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/22.0.0/
released:
  __type: date
  value: 2025-10-24
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/22.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/22.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/22.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/22.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/22.0.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/pyarrow-23]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/22.0.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
---

pyarrow 22, latest patch 22.0.0, released 2025-10-24.
