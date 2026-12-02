---
type: Release
cycle: "7"
latest: 7.0.0
lts: false
name: isort-7
product: isort
registry_source: https://pypi.org/project/isort/7.0.0/
released:
  __type: date
  value: 2025-10-11
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/isort/7.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/7.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/7.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/7.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/7.0.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/isort-8]]"
RELEASE_OF:
  - "[[Product/isort]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/isort/7.0.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/isort/7.0.0/
    target: "[[Release/python-3.15]]"
---

isort 7, latest patch 7.0.0, released 2025-10-11.
