---
type: Release
cycle: "1.19"
latest: 1.19.5
lts: false
name: numpy-1.19
product: numpy
registry_source: https://pypi.org/project/numpy/1.19.5/
released:
  __type: date
  value: 2020-06-20
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.19.5/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.19.5/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.19.5/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.19.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/numpy-1.20]]"
RELEASE_OF:
  - "[[Product/numpy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.19.5/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

NumPy 1.19, latest patch 1.19.5, released 2020-06-20.
