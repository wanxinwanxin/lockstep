---
type: Release
cycle: "3.3"
latest: "3.3"
lts: false
name: idna-3.3
product: idna
registry_source: https://pypi.org/project/idna/3.3/
released:
  __type: date
  value: 2021-10-12
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/idna-3.4]]"
RELEASE_OF:
  - "[[Product/idna]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.3/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/idna/3.3/
    target: "[[Release/python-3.15]]"
---

idna 3.3, latest patch 3.3, released 2021-10-12.
