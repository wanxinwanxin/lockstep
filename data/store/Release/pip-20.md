---
type: Release
cycle: "20"
latest: 20.3.4
lts: false
name: pip-20
product: pip
registry_source: https://pypi.org/project/pip/20.3.4/
released:
  __type: date
  value: 2020-01-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pip-21]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/20.3.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pip/20.3.4/
    target: "[[Release/python-3.15]]"
---

pip 20, latest patch 20.3.4, released 2020-01-21.
