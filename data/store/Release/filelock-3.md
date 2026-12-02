---
type: Release
cycle: "3"
latest: 3.32.7
lts: false
name: filelock-3
product: filelock
registry_source: https://pypi.org/project/filelock/3.32.7/
released:
  __type: date
  value: 2018-01-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/filelock/3.32.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/filelock/3.32.7/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/filelock/3.32.7/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/filelock/3.32.7/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/filelock/3.32.7/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/filelock/3.32.7/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/filelock-4.1.0]]"
RELEASE_OF:
  - "[[Product/filelock]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/filelock/3.32.7/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

filelock 3, latest patch 3.32.7, released 2018-01-05.
