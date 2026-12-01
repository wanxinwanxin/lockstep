---
type: Release
cycle: "3.1"
latest: 3.1.2
lts: false
name: pandas-3.1
product: pandas
registry_source: https://pypi.org/project/pandas/3.1.2/
released:
  __type: date
  value: 2026-10-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    spec: NumPy 2.0–2.5 (>=2.0.2 or >=2.3.3)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.1.2/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

pandas 3.1, latest patch 3.1.2, released 2026-10-22.
