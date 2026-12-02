---
type: Release
cycle: "1.4"
latest: 1.4.4
lts: false
name: pandas-1.4
product: pandas
registry_source: https://pypi.org/project/pandas/1.4.4/
released:
  __type: date
  value: 2022-01-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/pandas-1.5]]"
RELEASE_OF:
  - "[[Product/pandas]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/pandas-dev/pandas/issues/55519
    spec: NumPy 1.18–1.26 (built against NumPy 1; pandas 2.2.2 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pandas/1.4.4/
    spec: Python 3.8–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    spec: python-dateutil 2.8–2.9 (>=2.8.1)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pandas/1.4.4/
    spec: pytz 2020.4–2026 (>=2020.1)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: python-dateutil >=2.8.1, written when 2.x was the newest
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.8.1, written when 2.x was the newest
    source: https://pypi.org/project/pandas/1.4.4/
    target: "[[Release/python-dateutil-4.0]]"
---

pandas 1.4, latest patch 1.4.4, released 2022-01-22.
