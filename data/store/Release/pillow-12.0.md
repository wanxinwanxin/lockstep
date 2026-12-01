---
type: Release
cycle: "12.0"
latest: 12.0.0
lts: false
name: pillow-12.0
product: pillow
registry_source: https://pypi.org/project/pillow/12.0.0/
released:
  __type: date
  value: 2025-10-15
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.0.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/pillow-12.1]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.0.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
---

Pillow 12.0, latest patch 12.0.0, released 2025-10-15.
