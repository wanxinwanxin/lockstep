---
type: Release
cycle: 9.0.0
latest: 9.0.0
lts: false
name: tenacity-9.0.0
product: tenacity
registry_source: https://pypi.org/project/tenacity/9.0.0/
released:
  __type: date
  value: 2024-07-29
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/tenacity-9.1.2]]"
RELEASE_OF:
  - "[[Product/tenacity]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/9.0.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/tenacity/9.0.0/
    target: "[[Release/python-3.15]]"
---

tenacity 9.0.0, latest patch 9.0.0, released 2024-07-29.
