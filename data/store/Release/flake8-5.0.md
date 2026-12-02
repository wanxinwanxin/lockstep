---
type: Release
cycle: "5.0"
latest: 5.0.4
lts: false
name: flake8-5.0
needs:
  - mccabe<0.8.0,>=0.7.0
  - pycodestyle<2.10.0,>=2.9.0
  - pyflakes<2.6.0,>=2.5.0
product: flake8
registry_source: https://pypi.org/project/flake8/5.0.4/
released:
  __type: date
  value: 2022-07-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flake8-6.0]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/5.0.4/
    spec: importlib-metadata 1.1.3–3 (<4.3,>=1.1.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/5.0.4/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/5.0.4/
    target: "[[Release/python-3.15]]"
---

flake8 5.0, latest patch 5.0.4, released 2022-07-30.
