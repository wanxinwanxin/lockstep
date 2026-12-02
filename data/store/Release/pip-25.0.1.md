---
type: Release
cycle: 25.0.1
latest: 25.0.1
lts: false
name: pip-25.0.1
product: pip
registry_source: https://pypi.org/project/pip/25.0.1/
released:
  __type: date
  value: 2025-01-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-25.3]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/25.0.1/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pip/25.0.1/
    target: "[[Release/python-3.15]]"
---

pip 25.0.1, latest patch 25.0.1, released 2025-01-26.
