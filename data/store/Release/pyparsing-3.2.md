---
type: Release
cycle: "3.2"
latest: 3.2.5
lts: false
name: pyparsing-3.2
product: pyparsing
registry_source: https://pypi.org/project/pyparsing/3.2.5/
released:
  __type: date
  value: 2024-10-13
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pyparsing/3.2.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pyparsing/3.2.5/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pyparsing/3.2.5/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pyparsing/3.2.5/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pyparsing/3.2.5/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pyparsing/3.2.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyparsing-3.3]]"
RELEASE_OF:
  - "[[Product/pyparsing]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pyparsing/3.2.5/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pyparsing/3.2.5/
    target: "[[Release/python-3.15]]"
---

pyparsing 3.2, latest patch 3.2.5, released 2024-10-13.
