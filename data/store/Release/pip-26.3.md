---
type: Release
cycle: "26.3"
latest: "26.3"
lts: false
name: pip-26.3
product: pip
registry_source: https://pypi.org/project/pip/26.3/
released:
  __type: date
  value: 2026-04-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pip/26.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.3/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pip/26.3/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/pip]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pip/26.3/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

pip 26.3, latest patch 26.3, released 2026-04-26.
