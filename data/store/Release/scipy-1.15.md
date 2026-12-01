---
type: Release
cycle: "1.15"
latest: 1.15.3
lts: false
name: scipy-1.15
product: scipy
registry_source: https://pypi.org/project/scipy/1.15.3/
released:
  __type: date
  value: 2025-01-03
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/numpy-2.4]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.15.3/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/scipy-1.16]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.15.3/
    spec: NumPy 1.23–2.4 (<2.5,>=1.23.5)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.15.3/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
---

SciPy 1.15, latest patch 1.15.3, released 2025-01-03.
