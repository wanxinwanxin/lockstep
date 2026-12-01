---
type: Release
cycle: "9.2"
latest: 9.2.0
lts: false
name: pillow-9.2
product: pillow
registry_source: https://pypi.org/project/pillow/9.2.0/
released:
  __type: date
  value: 2022-07-01
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.2.0/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.2.0/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.2.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pillow-9.3]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.2.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
---

Pillow 9.2, latest patch 9.2.0, released 2022-07-01.
