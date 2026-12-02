---
type: Release
cycle: "2.18"
latest: 2.18.0
lts: false
name: pygments-2.18
product: pygments
registry_source: https://pypi.org/project/pygments/2.18.0/
released:
  __type: date
  value: 2024-05-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pygments-2.19]]"
RELEASE_OF:
  - "[[Product/pygments]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.18.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pygments/2.18.0/
    target: "[[Release/python-3.15]]"
---

Pygments 2.18, latest patch 2.18.0, released 2024-05-04.
