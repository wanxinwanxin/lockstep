---
type: Release
cycle: "8"
latest: 8.0.1
lts: false
name: isort-8
product: isort
registry_source: https://pypi.org/project/isort/8.0.1/
released:
  __type: date
  value: 2026-02-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/isort/8.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/8.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/8.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/8.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/8.0.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/isort-9]]"
RELEASE_OF:
  - "[[Product/isort]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/isort/8.0.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/isort/8.0.1/
    target: "[[Release/python-3.15]]"
---

isort 8, latest patch 8.0.1, released 2026-02-19.
