---
type: Release
cycle: "2.2"
latest: 2.2.6
lts: false
name: numpy-2.2
product: numpy
registry_source: https://pypi.org/project/numpy/2.2.6/
released:
  __type: date
  value: 2024-12-08
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.2.6/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.2.6/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.2.6/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.2.6/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/numpy-2.3]]"
RELEASE_OF:
  - "[[Product/numpy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.2.6/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
---

NumPy 2.2, latest patch 2.2.6, released 2024-12-08.
