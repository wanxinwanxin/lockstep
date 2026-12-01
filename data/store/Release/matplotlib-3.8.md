---
type: Release
cycle: "3.8"
latest: 3.8.4
lts: false
name: matplotlib-3.8
product: matplotlib
registry_source: https://pypi.org/project/matplotlib/3.8.4/
released:
  __type: date
  value: 2023-09-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.8.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/matplotlib-3.9]]"
RELEASE_OF:
  - "[[Product/matplotlib]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.8.4/
    spec: NumPy 1.21–2.5 (>=1.21)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.8.4/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
---

Matplotlib 3.8, latest patch 3.8.4, released 2023-09-15.
