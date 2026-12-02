---
type: Release
cycle: "3.6"
latest: 3.6.0
lts: false
name: flake8-3.6
needs:
  - configparser; python_version < "3.2"
  - enum34; python_version < "3.4"
  - mccabe<0.7.0,>=0.6.0
  - pycodestyle<2.5.0,>=2.4.0
  - pyflakes<2.1.0,>=2.0.0
product: flake8
registry_source: https://pypi.org/project/flake8/3.6.0/
released:
  __type: date
  value: 2018-10-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/flake8-3.7]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.6.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/flake8/3.6.0/
    target: "[[Release/python-3.9]]"
---

flake8 3.6, latest patch 3.6.0, released 2018-10-24.
