---
type: Release
cycle: "6.2"
latest: 6.2.2
lts: false
name: pillow-6.2
product: pillow
registry_source: https://pypi.org/project/pillow/6.2.2/
released:
  __type: date
  value: 2019-10-01
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/6.2.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/6.2.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/6.2.2/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pillow-7.0]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/6.2.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

Pillow 6.2, latest patch 6.2.2, released 2019-10-01.
