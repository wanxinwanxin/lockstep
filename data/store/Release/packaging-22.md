---
type: Release
cycle: "22"
latest: "22.0"
lts: false
name: packaging-22
product: packaging
registry_source: https://pypi.org/project/packaging/22.0/
released:
  __type: date
  value: 2022-12-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-23]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/packaging/22.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/packaging/22.0/
    target: "[[Release/python-3.15]]"
---

packaging 22, latest patch 22.0, released 2022-12-07.
