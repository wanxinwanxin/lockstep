---
type: Release
cycle: 9.1.2
latest: 9.1.2
lts: false
name: tenacity-9.1.2
product: tenacity
registry_source: https://pypi.org/project/tenacity/9.1.2/
released:
  __type: date
  value: 2025-04-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.1.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.1.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.1.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.1.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.1.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/tenacity-9.2.1]]"
RELEASE_OF:
  - "[[Product/tenacity]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.1.2/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/tenacity/9.1.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/tenacity/9.1.2/
    target: "[[Release/python-3.15]]"
---

tenacity 9.1.2, latest patch 9.1.2, released 2025-04-02.
