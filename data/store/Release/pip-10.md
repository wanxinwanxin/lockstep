---
type: Release
cycle: "10"
latest: 10.0.1
lts: false
name: pip-10
product: pip
registry_source: https://pypi.org/project/pip/10.0.1/
released:
  __type: date
  value: 2018-04-14
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/pip-18]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/10.0.1/
    spec: Python 3.6
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pip/10.0.1/
    target: "[[Release/python-3.9]]"
---

pip 10, latest patch 10.0.1, released 2018-04-14.
