---
type: Release
cycle: "2.22"
latest: "2.22"
lts: false
name: pycparser-2.22
product: pycparser
registry_source: https://pypi.org/project/pycparser/2.22/
released:
  __type: date
  value: 2024-03-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pycparser-2.23]]"
RELEASE_OF:
  - "[[Product/pycparser]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/2.22/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/python-3.15]]"
---

pycparser 2.22, latest patch 2.22, released 2024-03-30.
