---
type: Release
cycle: "2.9"
latest: 2.9.0
lts: false
name: pyjwt-2.9
product: pyjwt
registry_source: https://pypi.org/project/pyjwt/2.9.0/
released:
  __type: date
  value: 2024-08-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyjwt-2.10]]"
RELEASE_OF:
  - "[[Product/pyjwt]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.9.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pyjwt/2.9.0/
    target: "[[Release/python-3.15]]"
---

PyJWT 2.9, latest patch 2.9.0, released 2024-08-01.
