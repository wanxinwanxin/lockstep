---
type: Release
cycle: "2.33"
latest: 2.33.1
lts: false
name: requests-2.33
product: requests
registry_source: https://pypi.org/project/requests/2.33.1/
released:
  __type: date
  value: 2026-03-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/requests/2.33.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.33.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.33.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.33.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.33.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/requests-2.34]]"
RELEASE_OF:
  - "[[Product/requests]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/requests/2.33.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/requests/2.33.1/
    target: "[[Release/python-3.15]]"
---

Requests 2.33, latest patch 2.33.1, released 2026-03-25.
