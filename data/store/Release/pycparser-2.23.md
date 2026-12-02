---
type: Release
cycle: "2.23"
latest: "2.23"
lts: false
name: pycparser-2.23
product: pycparser
registry_source: https://pypi.org/project/pycparser/2.23/
released:
  __type: date
  value: 2025-09-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pycparser-3.0]]"
RELEASE_OF:
  - "[[Product/pycparser]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.23/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pycparser/2.23/
    target: "[[Release/python-3.15]]"
---

pycparser 2.23, latest patch 2.23, released 2025-09-09.
