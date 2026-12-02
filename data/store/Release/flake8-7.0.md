---
type: Release
cycle: "7.0"
latest: 7.0.0
lts: false
name: flake8-7.0
needs:
  - mccabe<0.8.0,>=0.7.0
  - pycodestyle<2.12.0,>=2.11.0
  - pyflakes<3.3.0,>=3.2.0
product: flake8
registry_source: https://pypi.org/project/flake8/7.0.0/
released:
  __type: date
  value: 2024-01-05
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flake8-7.1]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.0.0/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
---

flake8 7.0, latest patch 7.0.0, released 2024-01-05.
