---
type: Release
cycle: "3.5"
latest: 3.5.0
lts: false
name: flake8-3.5
needs:
  - configparser; python_version < "3.2"
  - enum34; python_version < "3.4"
  - mccabe<0.7.0,>=0.6.0
  - pycodestyle<2.4.0,>=2.0.0
  - pyflakes<1.7.0,>=1.5.0
product: flake8
registry_source: https://pypi.org/project/flake8/3.5.0/
released:
  __type: date
  value: 2017-10-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/flake8-3.6]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.5.0/
    spec: Python 3.6
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flake8/3.5.0/
    target: "[[Release/python-3.9]]"
---

flake8 3.5, latest patch 3.5.0, released 2017-10-23.
