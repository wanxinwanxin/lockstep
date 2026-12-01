---
type: Release
cycle: "1.5"
latest: 1.5.4
lts: false
name: scipy-1.5
product: scipy
registry_source: https://pypi.org/project/scipy/1.5.4/
released:
  __type: date
  value: 2020-06-21
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.5.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/scipy-1.6]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.5.4/
    spec: NumPy 1.16–2.5 (>=1.14.5)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.5.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

SciPy 1.5, latest patch 1.5.4, released 2020-06-21.
