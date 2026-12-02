---
type: Release
cycle: "25"
latest: 25.0.1
lts: false
name: pyarrow-25
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/25.0.1/
released:
  __type: date
  value: 2026-07-10
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/25.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/25.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/25.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/25.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/25.0.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/pyarrow-26]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/25.0.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
---

pyarrow 25, latest patch 25.0.1, released 2026-07-10.
