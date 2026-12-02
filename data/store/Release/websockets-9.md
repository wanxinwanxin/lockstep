---
type: Release
cycle: "9"
latest: "9.1"
lts: false
name: websockets-9
product: websockets
registry_source: https://pypi.org/project/websockets/9.1/
released:
  __type: date
  value: 2021-05-01
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/websockets/9.1/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/websockets/9.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/websockets/9.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/websockets/9.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/websockets-10]]"
RELEASE_OF:
  - "[[Product/websockets]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/websockets/9.1/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

websockets 9, latest patch 9.1, released 2021-05-01.
