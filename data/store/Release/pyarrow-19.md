---
type: Release
cycle: "19"
latest: 19.0.1
lts: false
name: pyarrow-19
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/19.0.1/
released:
  __type: date
  value: 2025-01-16
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/19.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/19.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/19.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/19.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/19.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyarrow-20]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/19.0.1/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
---

pyarrow 19, latest patch 19.0.1, released 2025-01-16.
