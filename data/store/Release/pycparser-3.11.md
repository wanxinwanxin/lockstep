---
type: Release
cycle: "3.11"
latest: "3.11"
lts: false
name: pycparser-3.11
product: pycparser
registry_source: https://pypi.org/project/pycparser/3.11/
released:
  __type: date
  value: 2026-10-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.11/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.11/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.11/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.11/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.11/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.11/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/pycparser-3.12]]"
RELEASE_OF:
  - "[[Product/pycparser]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pycparser/3.11/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

pycparser 3.11, latest patch 3.11, released 2026-10-09.
