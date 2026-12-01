---
type: Release
cycle: "8.1"
latest: 8.1.2
lts: false
name: pillow-8.1
product: pillow
registry_source: https://pypi.org/project/pillow/8.1.2/
released:
  __type: date
  value: 2021-01-02
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/8.1.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/8.1.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/8.1.2/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/8.1.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pillow-8.2]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/8.1.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

Pillow 8.1, latest patch 8.1.2, released 2021-01-02.
