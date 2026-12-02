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
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-dateutil-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/python-dateutil-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/tzdata-2020]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/tzdata-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/tzdata-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/tzdata-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/tzdata-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/tzdata-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    target: "[[Release/tzdata-2026]]"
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
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    spec: python-dateutil 2.9–4.0 (>=2.9.0)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/3.1.2/
    spec: tzdata 2020–2026 (any or any)
    target: "[[Product/tzdata]]"
---

pandas 3.1, latest patch 3.1.2, released 2026-10-22.
