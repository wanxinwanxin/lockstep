---
type: Release
cycle: "18"
latest: 18.1.0
lts: false
name: pyarrow-18
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/18.1.0/
released:
  __type: date
  value: 2024-10-28
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/18.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/18.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/18.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/18.1.0/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/18.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyarrow-19]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/18.1.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
---

pyarrow 18, latest patch 18.1.0, released 2024-10-28.
