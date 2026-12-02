---
type: Release
cycle: "3.0"
latest: "3.0"
lts: false
name: pycparser-3.0
product: pycparser
registry_source: https://pypi.org/project/pycparser/3.0/
released:
  __type: date
  value: 2026-01-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/pycparser-3.1]]"
RELEASE_OF:
  - "[[Product/pycparser]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pycparser/3.0/
    target: "[[Release/python-3.15]]"
---

pycparser 3.0, latest patch 3.0, released 2026-01-21.
