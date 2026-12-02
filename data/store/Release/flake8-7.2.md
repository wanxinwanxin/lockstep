---
type: Release
cycle: "7.2"
latest: 7.2.0
lts: false
name: flake8-7.2
needs:
  - mccabe<0.8.0,>=0.7.0
  - pycodestyle<2.14.0,>=2.13.0
  - pyflakes<3.4.0,>=3.3.0
product: flake8
registry_source: https://pypi.org/project/flake8/7.2.0/
released:
  __type: date
  value: 2025-03-29
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flake8-7.3]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/flake8/7.2.0/
    spec: Python 3.9–3.15
    target: "[[Product/python]]"
---

flake8 7.2, latest patch 7.2.0, released 2025-03-29.
