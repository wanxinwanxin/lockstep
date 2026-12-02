---
type: Release
cycle: "23"
latest: 23.3.2
lts: false
name: pip-23
product: pip
registry_source: https://pypi.org/project/pip/23.3.2/
released:
  __type: date
  value: 2023-01-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-24.0]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/23.3.2/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pip/23.3.2/
    target: "[[Release/python-3.15]]"
---

pip 23, latest patch 23.3.2, released 2023-01-30.
