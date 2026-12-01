---
type: Release
cycle: "1.18"
latest: 1.18.1
lts: false
name: scipy-1.18
product: scipy
registry_source: https://pypi.org/project/scipy/1.18.1/
released:
  __type: date
  value: 2026-06-19
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.18.1/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.18.1/
    spec: NumPy 2.0–2.5 (<2.8,>=2.0.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.18.1/
    spec: Python 3.12–3.15
    target: "[[Product/python]]"
---

SciPy 1.18, latest patch 1.18.1, released 2026-06-19.
