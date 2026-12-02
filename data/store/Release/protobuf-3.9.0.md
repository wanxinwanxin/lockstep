---
type: Release
cycle: 3.9.0
latest: 3.9.0
lts: false
name: protobuf-3.9.0
product: protobuf
registry_source: https://pypi.org/project/protobuf/3.9.0/
released:
  __type: date
  value: 2018-06-13
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/protobuf-3.17.3]]"
RELEASE_OF:
  - "[[Product/protobuf]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.9.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.9.0/
    spec: six 1.11–1.17 (>=1.9)
    target: "[[Product/six]]"
---

protobuf 3.9.0, latest patch 3.9.0, released 2018-06-13.
