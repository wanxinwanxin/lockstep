---
type: Release
cycle: "9.0"
latest: 9.0.1
lts: false
name: pillow-9.0
product: pillow
registry_source: https://pypi.org/project/pillow/9.0.1/
released:
  __type: date
  value: 2022-01-02
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pillow-9.1]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/9.0.1/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

Pillow 9.0, latest patch 9.0.1, released 2022-01-02.
