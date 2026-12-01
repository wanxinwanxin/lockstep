---
type: Release
cycle: "1.12"
latest: 1.12.0
lts: false
name: scipy-1.12
product: scipy
registry_source: https://pypi.org/project/scipy/1.12.0/
released:
  __type: date
  value: 2024-01-20
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.12.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/scipy-1.13]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.12.0/
    spec: NumPy 1.22–1.26 (<1.29.0,>=1.22.4)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.12.0/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
---

SciPy 1.12, latest patch 1.12.0, released 2024-01-20.
