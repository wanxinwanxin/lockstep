---
type: Release
cycle: "1.3"
latest: 1.3.5
lts: false
name: pandas-1.3
product: pandas
registry_source: https://pypi.org/project/pandas/1.3.5/
released:
  __type: date
  value: 2021-07-02
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.3.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pandas-1.4]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/pandas-dev/pandas/issues/55519
    spec: NumPy 1.17–1.26 (built against NumPy 1; pandas 2.2.2 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.3.5/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

pandas 1.3, latest patch 1.3.5, released 2021-07-02.
