---
type: Release
cycle: "2.31"
latest: 2.31.0
lts: false
name: requests-2.31
product: requests
registry_source: https://pypi.org/project/requests/2.31.0/
released:
  __type: date
  value: 2023-05-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/requests-2.32.4]]"
RELEASE_OF:
  - "[[Product/requests]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/requests/2.31.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.15]]"
---

Requests 2.31, latest patch 2.31.0, released 2023-05-22.
