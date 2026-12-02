---
type: Release
cycle: "4.0"
latest: 4.0.1
lts: false
name: flake8-4.0
needs:
  - mccabe<0.7.0,>=0.6.0
  - pycodestyle<2.9.0,>=2.8.0
  - pyflakes<2.5.0,>=2.4.0
product: flake8
registry_source: https://pypi.org/project/flake8/4.0.1/
released:
  __type: date
  value: 2021-10-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flake8-5.0]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/4.0.1/
    spec: importlib-metadata 0–3 (<4.3)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/4.0.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flake8/4.0.1/
    target: "[[Release/python-3.15]]"
---

flake8 4.0, latest patch 4.0.1, released 2021-10-11.
