---
type: Release
cycle: "9"
latest: 9.0.2
lts: false
name: isort-9
needs:
  - mypy-extensions>=1.1.0
product: isort
registry_source: https://pypi.org/project/isort/9.0.2/
released:
  __type: date
  value: 2026-08-26
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/isort/9.0.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/isort/9.0.2/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/isort/9.0.2/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/isort/9.0.2/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/isort/9.0.2/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/isort/9.0.2/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/isort]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/isort/9.0.2/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

isort 9, latest patch 9.0.2, released 2026-08-26.
