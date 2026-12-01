---
type: Release
cycle: "9.1"
latest: 9.1.1
lts: false
name: pillow-9.1
product: pillow
registry_source: https://pypi.org/project/pillow/9.1.1/
released:
  __type: date
  value: 2022-04-01
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.1.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.1.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.1.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pillow-9.2]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.1.1/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

Pillow 9.1, latest patch 9.1.1, released 2022-04-01.
