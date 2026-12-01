---
type: Release
breaking: pandas 2.0 removed the APIs deprecated in 1.x
breaking_source: https://pandas.pydata.org/docs/whatsnew/v2.0.0.html
cycle: "2.0"
latest: 2.0.3
lts: false
name: pandas-2.0
product: pandas
registry_source: https://pypi.org/project/pandas/2.0.3/
released:
  __type: date
  value: 2023-04-03
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pandas-2.1]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/pandas-dev/pandas/issues/55519
    spec: NumPy 1.20–1.26 (built against NumPy 1; pandas 2.2.2 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/2.0.3/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
---

pandas 2.0, latest patch 2.0.3, released 2023-04-03. Breaking release: pandas 2.0 removed the APIs deprecated in 1.x (https://pandas.pydata.org/docs/whatsnew/v2.0.0.html).
