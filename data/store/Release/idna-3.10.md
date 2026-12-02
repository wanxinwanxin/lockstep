---
type: Release
cycle: "3.10"
latest: "3.10"
lts: false
name: idna-3.10
product: idna
registry_source: https://pypi.org/project/idna/3.10/
released:
  __type: date
  value: 2024-09-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/idna-3.11]]"
RELEASE_OF:
  - "[[Product/idna]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.10/
    spec: Python 3.6–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/idna/3.10/
    target: "[[Release/python-3.15]]"
---

idna 3.10, latest patch 3.10, released 2024-09-15.
