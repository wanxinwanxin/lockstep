---
type: Release
cycle: "23"
latest: "23.2"
lts: false
name: packaging-23
product: packaging
registry_source: https://pypi.org/project/packaging/23.2/
released:
  __type: date
  value: 2023-01-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-24.0]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/packaging/23.2/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/packaging/23.2/
    target: "[[Release/python-3.15]]"
---

packaging 23, latest patch 23.2, released 2023-01-08.
