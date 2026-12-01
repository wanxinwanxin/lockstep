---
type: Release
cycle: "1.11"
latest: 1.11.4
lts: false
name: scipy-1.11
product: scipy
registry_source: https://pypi.org/project/scipy/1.11.4/
released:
  __type: date
  value: 2023-06-28
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.11.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/scipy-1.12]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.11.4/
    spec: NumPy 1.21–1.26 (<1.28.0,>=1.21.6)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.11.4/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
---

SciPy 1.11, latest patch 1.11.4, released 2023-06-28.
