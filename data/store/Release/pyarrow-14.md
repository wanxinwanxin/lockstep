---
type: Release
cycle: "14"
latest: 14.0.2
lts: false
name: pyarrow-14
product: pyarrow
registry_source: https://pypi.org/project/pyarrow/14.0.2/
released:
  __type: date
  value: 2023-11-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyarrow-15]]"
RELEASE_OF:
  - "[[Product/pyarrow]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pyarrow/14.0.2/
    spec: NumPy 1.16–1.26 (>=1.16.6)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/pyarrow/14.0.2/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: NumPy >=1.16.6, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-2.0]]"
  - declared: NumPy >=1.16.6, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-2.1]]"
  - declared: NumPy >=1.16.6, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-2.2]]"
  - declared: NumPy >=1.16.6, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-2.3]]"
  - declared: NumPy >=1.16.6, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-2.4]]"
  - declared: NumPy >=1.16.6, written when 1.x was the newest
    source: https://pypi.org/project/pyarrow/14.0.2/
    target: "[[Release/numpy-2.5]]"
---

pyarrow 14, latest patch 14.0.2, released 2023-11-01.
