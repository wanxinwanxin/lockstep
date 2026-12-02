---
type: Release
cycle: "2.19"
latest: 2.19.2
lts: false
name: pygments-2.19
product: pygments
registry_source: https://pypi.org/project/pygments/2.19.2/
released:
  __type: date
  value: 2025-01-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pygments-2.20]]"
RELEASE_OF:
  - "[[Product/pygments]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.19.2/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pygments/2.19.2/
    target: "[[Release/python-3.15]]"
---

Pygments 2.19, latest patch 2.19.2, released 2025-01-05.
