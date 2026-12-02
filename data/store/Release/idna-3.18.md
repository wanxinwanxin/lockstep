---
type: Release
cycle: "3.18"
latest: "3.18"
lts: false
name: idna-3.18
product: idna
registry_source: https://pypi.org/project/idna/3.18/
released:
  __type: date
  value: 2026-06-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.18/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.18/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.18/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.18/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.18/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/idna/3.18/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/idna-3.19]]"
RELEASE_OF:
  - "[[Product/idna]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/idna/3.18/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/idna/3.18/
    target: "[[Release/python-3.15]]"
---

idna 3.18, latest patch 3.18, released 2026-06-02.
