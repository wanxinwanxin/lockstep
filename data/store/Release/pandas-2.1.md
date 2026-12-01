---
type: Release
cycle: "2.1"
latest: 2.1.4
lts: false
name: pandas-2.1
product: pandas
registry_source: https://pypi.org/project/pandas/2.1.4/
released:
  __type: date
  value: 2023-08-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.1.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pandas-2.2]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.1.4/
    spec: NumPy 1.22–1.26 (<2,>=1.22.4 or <2,>=1.23.2 or <2,>=1.26.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.1.4/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
---

pandas 2.1, latest patch 2.1.4, released 2023-08-30.
