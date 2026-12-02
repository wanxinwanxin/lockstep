---
type: Release
cycle: "2.16"
latest: 2.16.1
lts: false
name: pygments-2.16
product: pygments
registry_source: https://pypi.org/project/pygments/2.16.1/
released:
  __type: date
  value: 2023-08-06
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pygments-2.17]]"
RELEASE_OF:
  - "[[Product/pygments]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pygments/2.16.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pygments/2.16.1/
    target: "[[Release/python-3.15]]"
---

Pygments 2.16, latest patch 2.16.1, released 2023-08-06.
