---
type: Release
cycle: 9.2.1
latest: 9.2.1
lts: false
name: tenacity-9.2.1
product: tenacity
registry_source: https://pypi.org/project/tenacity/9.2.1/
released:
  __type: date
  value: 2026-02-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.2.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.2.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.2.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.2.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.2.1/
    target: "[[Release/python-3.14]]"
RELEASE_OF:
  - "[[Product/tenacity]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.2.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/tenacity/9.2.1/
    target: "[[Release/python-3.15]]"
---

tenacity 9.2.1, latest patch 9.2.1, released 2026-02-05.
