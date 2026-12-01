---
type: Release
cycle: "2.4"
latest: 2.4.6
lts: false
name: numpy-2.4
product: numpy
registry_source: https://pypi.org/project/numpy/2.4.6/
released:
  __type: date
  value: 2026-01-10
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.4.6/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.4.6/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.4.6/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.4.6/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/numpy-2.5]]"
RELEASE_OF:
  - "[[Product/numpy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.4.6/
    spec: Python 3.11–3.14
    target: "[[Product/python]]"
---

NumPy 2.4, latest patch 2.4.6, released 2026-01-10.
