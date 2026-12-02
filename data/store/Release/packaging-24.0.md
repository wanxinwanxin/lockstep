---
type: Release
cycle: "24.0"
latest: "24.0"
lts: false
name: packaging-24.0
product: packaging
registry_source: https://pypi.org/project/packaging/24.0/
released:
  __type: date
  value: 2024-03-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-24.2]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.0/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/packaging/24.0/
    target: "[[Release/python-3.15]]"
---

packaging 24.0, latest patch 24.0, released 2024-03-10.
