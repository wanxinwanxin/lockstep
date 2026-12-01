---
type: Release
cycle: "1.7"
latest: 1.7.3
lts: false
name: scipy-1.7
product: scipy
registry_source: https://pypi.org/project/scipy/1.7.3/
released:
  __type: date
  value: 2021-06-20
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/numpy-1.22]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.7.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/scipy-1.8]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.7.3/
    spec: NumPy 1.16–1.22 (<1.23.0,>=1.16.5)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.7.3/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

SciPy 1.7, latest patch 1.7.3, released 2021-06-20.
