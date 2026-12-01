---
type: Release
cycle: "1.18"
latest: 1.18.5
lts: false
name: numpy-1.18
product: numpy
registry_source: https://pypi.org/project/numpy/1.18.5/
released:
  __type: date
  value: 2019-12-22
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.18.5/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.18.5/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.18.5/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/numpy-1.19]]"
RELEASE_OF:
  - "[[Product/numpy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.18.5/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

NumPy 1.18, latest patch 1.18.5, released 2019-12-22.
