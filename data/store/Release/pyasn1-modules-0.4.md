---
type: Release
cycle: "0.4"
latest: 0.4.2
lts: false
name: pyasn1-modules-0.4
product: pyasn1-modules
registry_source: https://pypi.org/project/pyasn1-modules/0.4.2/
released:
  __type: date
  value: 2024-03-26
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/pyasn1-0.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.9]]"
RELEASE_OF:
  - "[[Product/pyasn1-modules]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    spec: pyasn1 0.6 (<0.7.0,>=0.6.1)
    target: "[[Product/pyasn1]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pyasn1-modules/0.4.2/
    target: "[[Release/python-3.15]]"
---

pyasn1-modules 0.4, latest patch 0.4.2, released 2024-03-26.
