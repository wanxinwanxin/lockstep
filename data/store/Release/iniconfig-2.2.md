---
type: Release
cycle: "2.2"
latest: 2.2.0
lts: false
name: iniconfig-2.2
product: iniconfig
registry_source: https://pypi.org/project/iniconfig/2.2.0/
released:
  __type: date
  value: 2025-10-18
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/iniconfig/2.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/iniconfig/2.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/iniconfig/2.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/iniconfig/2.2.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/iniconfig/2.2.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/iniconfig-2.3]]"
RELEASE_OF:
  - "[[Product/iniconfig]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/iniconfig/2.2.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/iniconfig/2.2.0/
    target: "[[Release/python-3.15]]"
---

iniconfig 2.2, latest patch 2.2.0, released 2025-10-18.
