---
type: Release
cycle: "2.10"
latest: 2.10.1
lts: false
name: pyjwt-2.10
product: pyjwt
registry_source: https://pypi.org/project/pyjwt/2.10.1/
released:
  __type: date
  value: 2024-11-17
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.10.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.10.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.10.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.10.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.10.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyjwt-2.11]]"
RELEASE_OF:
  - "[[Product/pyjwt]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.10.1/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pyjwt/2.10.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pyjwt/2.10.1/
    target: "[[Release/python-3.15]]"
---

PyJWT 2.10, latest patch 2.10.1, released 2024-11-17.
