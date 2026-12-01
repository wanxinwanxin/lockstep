---
type: Release
cycle: "1.16"
latest: 1.16.3
lts: false
name: scipy-1.16
product: scipy
registry_source: https://pypi.org/project/scipy/1.16.3/
released:
  __type: date
  value: 2025-06-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.16.3/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/scipy-1.17]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.16.3/
    spec: NumPy 1.25–2.5 (<2.6,>=1.25.2)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.16.3/
    spec: Python 3.11–3.14
    target: "[[Product/python]]"
---

SciPy 1.16, latest patch 1.16.3, released 2025-06-22.
