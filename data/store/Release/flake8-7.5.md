---
type: Release
cycle: "7.5"
latest: 7.5.0
lts: false
name: flake8-7.5
needs:
  - mccabe<0.8.0,>=0.7.0
  - pycodestyle<2.16.0,>=2.15.0
  - pyflakes<4.2.0,>=4.1.0
product: flake8
registry_source: https://pypi.org/project/flake8/7.5.0/
released:
  __type: date
  value: 2026-10-28
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.5.0/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.5.0/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.5.0/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.5.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.5.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.5.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

flake8 7.5, latest patch 7.5.0, released 2026-10-28.
