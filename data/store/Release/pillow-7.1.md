---
type: Release
cycle: "7.1"
latest: 7.1.2
lts: false
name: pillow-7.1
product: pillow
registry_source: https://pypi.org/project/pillow/7.1.2/
released:
  __type: date
  value: 2020-04-01
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/7.1.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/7.1.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/7.1.2/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pillow-7.2]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/7.1.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

Pillow 7.1, latest patch 7.1.2, released 2020-04-01.
