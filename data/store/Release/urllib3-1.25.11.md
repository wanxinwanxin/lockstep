---
type: Release
cycle: 1.25.11
latest: 1.25.11
lts: false
name: urllib3-1.25.11
product: urllib3
registry_source: https://pypi.org/project/urllib3/1.25.11/
released:
  __type: date
  value: 2020-01-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/1.25.11/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/1.25.11/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/1.25.11/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/1.25.11/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/urllib3-1.26.9]]"
RELEASE_OF:
  - "[[Product/urllib3]]"
REQUIRES:
  - evidence: wheel
    source: https://github.com/urllib3/urllib3/blob/main/CHANGES.rst#1265-2021-05-26
    spec: Python 3.6–3.9 (Python 3.12 broke the six.moves importer that urllib3 before 1.26.5 vendors (six 1.12); requests before 2.25 caps urllib3 below 1.26; urllib3 1.26.5 is the first release for Python 3.12)
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/urllib3/1.25.11/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/urllib3/1.25.11/
    target: "[[Release/python-3.11]]"
---

urllib3 1.25.11, latest patch 1.25.11, released 2020-01-21.
