---
type: Release
cycle: "26"
latest: 26.1.0
lts: false
name: attrs-26
product: attrs
registry_source: https://pypi.org/project/attrs/26.1.0/
released:
  __type: date
  value: 2026-03-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/attrs/26.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/26.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/26.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/26.1.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/26.1.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/26.1.0/
    target: "[[Release/python-3.9]]"
RELEASE_OF:
  - "[[Product/attrs]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/attrs/26.1.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/attrs/26.1.0/
    target: "[[Release/python-3.15]]"
---

attrs 26, latest patch 26.1.0, released 2026-03-19.
