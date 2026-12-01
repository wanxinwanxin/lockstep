---
type: Release
cycle: "12.1"
latest: 12.1.1
lts: false
name: pillow-12.1
product: pillow
registry_source: https://pypi.org/project/pillow/12.1.1/
released:
  __type: date
  value: 2026-01-02
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.1.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.1.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.1.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.1.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/pillow-12.2]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/12.1.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
---

Pillow 12.1, latest patch 12.1.1, released 2026-01-02.
