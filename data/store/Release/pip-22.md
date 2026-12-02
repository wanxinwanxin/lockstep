---
type: Release
cycle: "22"
latest: 22.3.1
lts: false
name: pip-22
product: pip
registry_source: https://pypi.org/project/pip/22.3.1/
released:
  __type: date
  value: 2022-01-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-23]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/22.3.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pip/22.3.1/
    target: "[[Release/python-3.15]]"
---

pip 22, latest patch 22.3.1, released 2022-01-30.
