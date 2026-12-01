---
type: Release
cycle: "1.8"
latest: 1.8.1
lts: false
name: scipy-1.8
product: scipy
registry_source: https://pypi.org/project/scipy/1.8.1/
released:
  __type: date
  value: 2022-02-05
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/numpy-1.24]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.8.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/scipy-1.9]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.8.1/
    spec: NumPy 1.17–1.24 (<1.25.0,>=1.17.3)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.8.1/
    spec: Python 3.8–3.10
    target: "[[Product/python]]"
---

SciPy 1.8, latest patch 1.8.1, released 2022-02-05.
