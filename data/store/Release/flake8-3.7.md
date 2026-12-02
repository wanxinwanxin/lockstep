---
type: Release
cycle: "3.7"
latest: 3.7.9
lts: false
name: flake8-3.7
needs:
  - configparser; python_version < "3.2"
  - entrypoints<0.4.0,>=0.3.0
  - enum34; python_version < "3.4"
  - functools32; python_version < "3.2"
  - mccabe<0.7.0,>=0.6.0
  - pycodestyle<2.6.0,>=2.5.0
  - pyflakes<2.2.0,>=2.1.0
  - typing; python_version < "3.5"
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
