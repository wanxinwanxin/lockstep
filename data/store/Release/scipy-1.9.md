---
type: Release
cycle: "1.9"
latest: 1.9.3
lts: false
name: scipy-1.9
product: scipy
registry_source: https://pypi.org/project/scipy/1.9.3/
released:
  __type: date
  value: 2022-07-29
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/numpy-1.25]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.9.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/scipy-1.10]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.9.3/
    spec: NumPy 1.18–1.25 (<1.26.0,>=1.18.5)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.9.3/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
---

SciPy 1.9, latest patch 1.9.3, released 2022-07-29.
