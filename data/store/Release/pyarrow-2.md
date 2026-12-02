---
type: Release
cycle: "2"
latest: 2.0.0
lts: false
name: pyarrow-2
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/2.0.0/
released:
  __type: date
  value: 2020-10-19
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pyarrow-3]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/2.0.0/
    spec: NumPy 1.16–1.26 (>=1.14)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/2.0.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: NumPy >=1.14, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-2.0]]"
  - declared: NumPy >=1.14, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-2.1]]"
  - declared: NumPy >=1.14, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-2.2]]"
  - declared: NumPy >=1.14, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-2.3]]"
  - declared: NumPy >=1.14, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-2.4]]"
  - declared: NumPy >=1.14, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/2.0.0/
    target: "[[Release/numpy-2.5]]"
---

pyarrow 2, latest patch 2.0.0, released 2020-10-19.
