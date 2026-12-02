---
type: Release
cycle: "25.3"
latest: "25.3"
lts: false
name: pip-25.3
product: pip
registry_source: https://pypi.org/project/pip/25.3/
released:
  __type: date
  value: 2025-04-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/25.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.3/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-26.0.1]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/25.3/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pip/25.3/
    target: "[[Release/python-3.15]]"
---

pip 25.3, latest patch 25.3, released 2025-04-26.
