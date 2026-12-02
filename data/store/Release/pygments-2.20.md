---
type: Release
cycle: "2.20"
latest: 2.20.0
lts: false
name: pygments-2.20
product: pygments
registry_source: https://pypi.org/project/pygments/2.20.0/
released:
  __type: date
  value: 2026-03-29
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.20.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.20.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.20.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.20.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.20.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.20.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pygments-2.21]]"
RELEASE_OF:
  - "[[Product/pygments]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.20.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pygments/2.20.0/
    target: "[[Release/python-3.15]]"
---

Pygments 2.20, latest patch 2.20.0, released 2026-03-29.
