---
type: Release
cycle: "3.4"
latest: "3.4"
lts: false
name: idna-3.4
product: idna
registry_source: https://pypi.org/project/idna/3.4/
released:
  __type: date
  value: 2022-09-14
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/idna-3.5]]"
RELEASE_OF:
  - "[[Product/idna]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.4/
    spec: Python 3.6–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/idna/3.4/
    target: "[[Release/python-3.15]]"
---

idna 3.4, latest patch 3.4, released 2022-09-14.
