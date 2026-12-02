---
type: Release
cycle: 24.3.1
latest: 24.3.1
lts: false
name: pip-24.3.1
product: pip
registry_source: https://pypi.org/project/pip/24.3.1/
released:
  __type: date
  value: 2024-06-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-25.0.1]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/24.3.1/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pip/24.3.1/
    target: "[[Release/python-3.15]]"
---

pip 24.3.1, latest patch 24.3.1, released 2024-06-20.
