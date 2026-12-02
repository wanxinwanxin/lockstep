---
type: Release
cycle: 3.17.3
latest: 3.17.3
lts: false
name: protobuf-3.17.3
product: protobuf
registry_source: https://pypi.org/project/protobuf/3.17.3/
released:
  __type: date
  value: 2019-08-06
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/protobuf-3.20.3]]"
RELEASE_OF:
  - "[[Product/protobuf]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.17.3/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.17.3/
    spec: six 1.11–1.17 (>=1.9)
    target: "[[Product/six]]"
---

protobuf 3.17.3, latest patch 3.17.3, released 2019-08-06.
