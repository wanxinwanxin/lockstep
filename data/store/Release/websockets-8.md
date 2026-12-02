---
type: Release
cycle: "8"
latest: "8.1"
lts: false
name: websockets-8
product: websockets
registry_source: https://pypi.org/project/websockets/8.1/
released:
  __type: date
  value: 2019-07-07
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/websockets/8.1/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/websockets/8.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/websockets/8.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/websockets-9]]"
RELEASE_OF:
  - "[[Product/websockets]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/websockets/8.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

websockets 8, latest patch 8.1, released 2019-07-07.
