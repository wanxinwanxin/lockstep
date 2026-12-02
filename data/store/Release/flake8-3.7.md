---
type: Release
cycle: "3.7"
latest: 3.7.9
lts: false
name: flake8-3.7
product: flake8
registry_source: https://pypi.org/project/flake8/3.7.9/
released:
  __type: date
  value: 2019-01-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/flake8-3.8]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.7.9/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.7.9/
    target: "[[Release/python-3.9]]"
---

flake8 3.7, latest patch 3.7.9, released 2019-01-30.
