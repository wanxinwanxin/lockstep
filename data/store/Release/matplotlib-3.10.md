---
type: Release
cycle: "3.10"
latest: 3.10.9
lts: false
name: matplotlib-3.10
product: matplotlib
registry_source: https://pypi.org/project/matplotlib/3.10.9/
released:
  __type: date
  value: 2024-12-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.10.9/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/matplotlib-3.11]]"
RELEASE_OF:
  - "[[Product/matplotlib]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.10.9/
    spec: NumPy 1.23–2.5 (>=1.23)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.10.9/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
---

Matplotlib 3.10, latest patch 3.10.9, released 2024-12-14.
