---
type: Release
cycle: "25"
latest: "25.0"
lts: false
name: packaging-25
product: packaging
registry_source: https://pypi.org/project/packaging/25.0/
released:
  __type: date
  value: 2025-04-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-26.2]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/packaging/25.0/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/packaging/25.0/
    target: "[[Release/python-3.15]]"
---

packaging 25, latest patch 25.0, released 2025-04-19.
