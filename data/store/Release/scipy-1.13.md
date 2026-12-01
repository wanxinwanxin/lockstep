---
type: Release
cycle: "1.13"
latest: 1.13.1
lts: false
name: scipy-1.13
product: scipy
registry_source: https://pypi.org/project/scipy/1.13.1/
released:
  __type: date
  value: 2024-04-02
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/numpy-2.2]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.13.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/scipy-1.14]]"
RELEASE_OF:
  - "[[Product/scipy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scipy/1.13.1/
    spec: NumPy 1.22–2.2 (<2.3,>=1.22.4)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scipy/1.13.1/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
---

SciPy 1.13, latest patch 1.13.1, released 2024-04-02.
