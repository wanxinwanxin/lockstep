---
type: Release
cycle: "2.6"
latest: 2.6.3
lts: false
name: urllib3-2.6
product: urllib3
registry_source: https://pypi.org/project/urllib3/2.6.3/
released:
  __type: date
  value: 2025-12-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.6.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.6.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.6.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.6.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.6.3/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.6.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/urllib3-2.7]]"
RELEASE_OF:
  - "[[Product/urllib3]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.6.3/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/urllib3/2.6.3/
    target: "[[Release/python-3.15]]"
---

urllib3 2.6, latest patch 2.6.3, released 2025-12-05.
