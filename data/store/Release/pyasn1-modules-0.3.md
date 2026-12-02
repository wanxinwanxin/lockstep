---
type: Release
cycle: "0.3"
latest: 0.3.0
lts: false
name: pyasn1-modules-0.3
product: pyasn1-modules
registry_source: https://pypi.org/project/pyasn1-modules/0.3.0/
released:
  __type: date
  value: 2023-04-20
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/pyasn1-0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/pyasn1-0.5]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyasn1-modules-0.4]]"
RELEASE_OF:
  - "[[Product/pyasn1-modules]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    spec: pyasn1 0.4–0.5 (<0.6.0,>=0.4.6)
    target: "[[Product/pyasn1]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    spec: Python 3.6–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pyasn1-modules/0.3.0/
    target: "[[Release/python-3.15]]"
---

pyasn1-modules 0.3, latest patch 0.3.0, released 2023-04-20.
