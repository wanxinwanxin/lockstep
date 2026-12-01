---
type: Release
cycle: "3.6"
latest: 3.6.3
lts: false
name: matplotlib-3.6
product: matplotlib
registry_source: https://pypi.org/project/matplotlib/3.6.3/
released:
  __type: date
  value: 2022-09-16
COMPATIBLE_WITH:
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.16]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.17]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.18]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.19]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.20]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.21]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.22]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.23]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.24]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.25]]"
  - evidence: issue-tracker
    source: https://github.com/numpy/numpy/issues/26191
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.6.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.6.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.6.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.6.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/matplotlib-3.7]]"
RELEASE_OF:
  - "[[Product/matplotlib]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/matplotlib/matplotlib/issues/26778
    spec: NumPy 1.16–1.26 (built against NumPy 1; Matplotlib 3.8.4 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.6.3/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
---

Matplotlib 3.6, latest patch 3.6.3, released 2022-09-16.
