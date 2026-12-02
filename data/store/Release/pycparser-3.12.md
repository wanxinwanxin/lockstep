---
type: Release
cycle: "3.12"
latest: "3.12"
lts: false
name: pycparser-3.12
product: pycparser
registry_source: https://pypi.org/project/pycparser/3.12/
released:
  __type: date
  value: 2026-10-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.12/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.12/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.12/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.12/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.12/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/pycparser]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.12/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

pycparser 3.12, latest patch 3.12, released 2026-10-22.
