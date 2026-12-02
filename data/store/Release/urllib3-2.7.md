---
type: Release
cycle: "2.7"
latest: 2.7.0
lts: false
name: urllib3-2.7
product: urllib3
registry_source: https://pypi.org/project/urllib3/2.7.0/
released:
  __type: date
  value: 2026-05-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.7.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.7.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.7.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.7.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.7.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/urllib3-2.8]]"
RELEASE_OF:
  - "[[Product/urllib3]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.7.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/urllib3/2.7.0/
    target: "[[Release/python-3.15]]"
---

urllib3 2.7, latest patch 2.7.0, released 2026-05-07.
