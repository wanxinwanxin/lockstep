---
type: Release
cycle: "1.17"
latest: 1.17.1
lts: false
name: scipy-1.17
product: scipy
registry_source: https://pypi.org/project/scipy/1.17.1/
released:
  __type: date
  value: 2026-01-10
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.17.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/scipy-1.18]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.17.1/
    spec: NumPy 1.26–2.5 (<2.7,>=1.26.4)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.17.1/
    spec: Python 3.11–3.14
    target: "[[Product/python]]"
---

SciPy 1.17, latest patch 1.17.1, released 2026-01-10.
