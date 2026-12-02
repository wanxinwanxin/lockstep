---
type: Release
cycle: "1"
latest: 1.0.1
lts: false
name: pyarrow-1
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/1.0.1/
released:
  __type: date
  value: 2020-07-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/1.0.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pyarrow-2]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/1.0.1/
    spec: NumPy 1.16–2.5 (>=1.14)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/1.0.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

pyarrow 1, latest patch 1.0.1, released 2020-07-24.
