---
type: Release
cycle: "7.4"
latest: 7.4.1
lts: false
name: flake8-7.4
needs:
  - mccabe<0.8.0,>=0.7.0
  - pycodestyle<2.16.0,>=2.15.0
  - pyflakes<4.1.0,>=4.0.0
product: flake8
registry_source: https://pypi.org/project/flake8/7.4.1/
released:
  __type: date
  value: 2026-09-22
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.4.1/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.4.1/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.4.1/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.4.1/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.4.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.4.1/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/flake8-7.5]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.4.1/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

flake8 7.4, latest patch 7.4.1, released 2026-09-22.
