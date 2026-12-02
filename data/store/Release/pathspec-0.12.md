---
type: Release
cycle: "0.12"
latest: 0.12.1
lts: false
name: pathspec-0.12
product: pathspec
registry_source: https://pypi.org/project/pathspec/0.12.1/
released:
  __type: date
  value: 2023-12-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pathspec-1.0]]"
RELEASE_OF:
  - "[[Product/pathspec]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pathspec/0.12.1/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pathspec/0.12.1/
    target: "[[Release/python-3.15]]"
---

pathspec 0.12, latest patch 0.12.1, released 2023-12-09.
