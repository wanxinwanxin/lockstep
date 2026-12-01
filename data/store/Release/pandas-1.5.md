---
type: Release
cycle: "1.5"
latest: 1.5.3
lts: false
name: pandas-1.5
product: pandas
registry_source: https://pypi.org/project/pandas/1.5.3/
released:
  __type: date
  value: 2022-09-19
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.5.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pandas-2.0]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.5.3/
    spec: NumPy 1.20–2.5 (>=1.20.3 or >=1.21.0 or >=1.23.2)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.5.3/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
---

pandas 1.5, latest patch 1.5.3, released 2022-09-19.
