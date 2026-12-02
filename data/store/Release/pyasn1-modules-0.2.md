---
type: Release
cycle: "0.2"
latest: 0.2.8
lts: false
name: pyasn1-modules-0.2
product: pyasn1-modules
registry_source: https://pypi.org/project/pyasn1-modules/0.2.8/
released:
  __type: date
  value: 2017-11-23
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/pyasn1-0.4]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pyasn1-modules-0.3]]"
RELEASE_OF:
  - "[[Product/pyasn1-modules]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    spec: pyasn1 0.4 (<0.5.0,>=0.4.6)
    target: "[[Product/pyasn1]]"
  - evidence: classifier
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pyasn1-modules/0.2.8/
    target: "[[Release/python-3.9]]"
---

pyasn1-modules 0.2, latest patch 0.2.8, released 2017-11-23.
