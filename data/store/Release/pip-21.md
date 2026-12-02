---
type: Release
cycle: "21"
latest: 21.3.1
lts: false
name: pip-21
product: pip
registry_source: https://pypi.org/project/pip/21.3.1/
released:
  __type: date
  value: 2021-01-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-22]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/21.3.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pip/21.3.1/
    target: "[[Release/python-3.15]]"
---

pip 21, latest patch 21.3.1, released 2021-01-23.
