---
type: Release
cycle: 5.13.2
latest: 5.13.2
lts: false
name: isort-5.13.2
product: isort
registry_source: https://pypi.org/project/isort/5.13.2/
released:
  __type: date
  value: 2023-01-28
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/isort-6]]"
RELEASE_OF:
  - "[[Product/isort]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/isort/5.13.2/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/isort/5.13.2/
    target: "[[Release/python-3.15]]"
---

isort 5.13.2, latest patch 5.13.2, released 2023-01-28.
