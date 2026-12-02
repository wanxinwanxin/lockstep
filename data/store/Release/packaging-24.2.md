---
type: Release
cycle: "24.2"
latest: "24.2"
lts: false
name: packaging-24.2
product: packaging
registry_source: https://pypi.org/project/packaging/24.2/
released:
  __type: date
  value: 2024-06-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-25]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/packaging/24.2/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/packaging/24.2/
    target: "[[Release/python-3.15]]"
---

packaging 24.2, latest patch 24.2, released 2024-06-09.
