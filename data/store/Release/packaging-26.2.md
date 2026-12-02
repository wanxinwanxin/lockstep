---
type: Release
cycle: "26.2"
latest: "26.2"
lts: false
name: packaging-26.2
product: packaging
registry_source: https://pypi.org/project/packaging/26.2/
released:
  __type: date
  value: 2026-01-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-26.3]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/packaging/26.2/
    spec: Python 3.8–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/packaging/26.2/
    target: "[[Release/python-3.15]]"
---

packaging 26.2, latest patch 26.2, released 2026-01-21.
