---
type: Release
cycle: "20"
latest: 20.0.0
lts: false
name: pyarrow-20
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/20.0.0/
released:
  __type: date
  value: 2025-04-27
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/20.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/20.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/20.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/20.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/20.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyarrow-21]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/20.0.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
---

pyarrow 20, latest patch 20.0.0, released 2025-04-27.
