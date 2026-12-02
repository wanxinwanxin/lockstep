---
type: Release
cycle: "2.2"
latest: 2.2.3
lts: false
name: urllib3-2.2
product: urllib3
registry_source: https://pypi.org/project/urllib3/2.2.3/
released:
  __type: date
  value: 2024-01-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/urllib3-2.3]]"
RELEASE_OF:
  - "[[Product/urllib3]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.2.3/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/urllib3/2.2.3/
    target: "[[Release/python-3.15]]"
---

urllib3 2.2, latest patch 2.2.3, released 2024-01-30.
