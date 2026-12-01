---
type: Release
cycle: "3.0"
latest: 3.0.6
lts: false
name: pandas-3.0
product: pandas
registry_source: https://pypi.org/project/pandas/3.0.6/
released:
  __type: date
  value: 2026-01-21
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.0.6/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/pandas-3.1]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.0.6/
    spec: NumPy 1.26–2.5 (>=1.26.0 or >=2.3.3)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/3.0.6/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

pandas 3.0, latest patch 3.0.6, released 2026-01-21.
