---
type: Release
cycle: "1.4"
latest: 1.4.1
lts: false
name: scipy-1.4
product: scipy
registry_source: https://pypi.org/project/scipy/1.4.1/
released:
  __type: date
  value: 2019-12-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/scipy-1.5]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.4.1/
    spec: NumPy 1.16–1.26 (>=1.13.3)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.4.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: NumPy >=1.13.3, written when 1.x was the newest
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-2.0]]"
  - declared: NumPy >=1.13.3, written when 1.x was the newest
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-2.1]]"
  - declared: NumPy >=1.13.3, written when 1.x was the newest
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-2.2]]"
  - declared: NumPy >=1.13.3, written when 1.x was the newest
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-2.3]]"
  - declared: NumPy >=1.13.3, written when 1.x was the newest
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-2.4]]"
  - declared: NumPy >=1.13.3, written when 1.x was the newest
    source: https://pypi.org/project/scipy/1.4.1/
    target: "[[Release/numpy-2.5]]"
---

SciPy 1.4, latest patch 1.4.1, released 2019-12-16.
