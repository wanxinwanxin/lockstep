---
type: Release
cycle: 4.3.21
latest: 4.3.21
lts: false
name: isort-4.3.21
needs:
  - backports-functools-lru-cache; python_version < "3.2"
  - futures; python_version < "3.2"
product: isort
registry_source: https://pypi.org/project/isort/4.3.21/
released:
  __type: date
  value: 2018-02-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/isort-5.10.1]]"
RELEASE_OF:
  - "[[Product/isort]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/isort/4.3.21/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/isort/4.3.21/
    target: "[[Release/python-3.9]]"
---

isort 4.3.21, latest patch 4.3.21, released 2018-02-01.
