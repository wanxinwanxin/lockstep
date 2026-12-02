---
type: Release
cycle: "2.4"
latest: 2.4.0
lts: false
name: urllib3-2.4
product: urllib3
registry_source: https://pypi.org/project/urllib3/2.4.0/
released:
  __type: date
  value: 2025-04-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.4.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.4.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.4.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.4.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.4.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/urllib3-2.5]]"
RELEASE_OF:
  - "[[Product/urllib3]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.4.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/urllib3/2.4.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/urllib3/2.4.0/
    target: "[[Release/python-3.15]]"
---

urllib3 2.4, latest patch 2.4.0, released 2025-04-10.
