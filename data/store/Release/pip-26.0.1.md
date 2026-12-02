---
type: Release
cycle: 26.0.1
latest: 26.0.1
lts: false
name: pip-26.0.1
product: pip
registry_source: https://pypi.org/project/pip/26.0.1/
released:
  __type: date
  value: 2026-01-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/26.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.0.1/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-26.3]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/26.0.1/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pip/26.0.1/
    target: "[[Release/python-3.15]]"
---

pip 26.0.1, latest patch 26.0.1, released 2026-01-31.
