---
type: Release
cycle: "2.3"
latest: 2.3.3
lts: false
name: pandas-2.3
product: pandas
registry_source: https://pypi.org/project/pandas/2.3.3/
released:
  __type: date
  value: 2025-06-05
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.3.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pandas-3.0]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.3.3/
    spec: NumPy 1.22–2.5 (>=1.22.4 or >=1.23.2 or >=1.26.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.3.3/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
---

pandas 2.3, latest patch 2.3.3, released 2025-06-05.
