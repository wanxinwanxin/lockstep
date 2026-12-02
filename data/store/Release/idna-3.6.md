---
type: Release
cycle: "3.6"
latest: "3.6"
lts: false
name: idna-3.6
product: idna
registry_source: https://pypi.org/project/idna/3.6/
released:
  __type: date
  value: 2023-11-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/idna-3.7]]"
RELEASE_OF:
  - "[[Product/idna]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.6/
    spec: Python 3.6–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/idna/3.6/
    target: "[[Release/python-3.15]]"
---

idna 3.6, latest patch 3.6, released 2023-11-25.
