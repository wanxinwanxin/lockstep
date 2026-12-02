---
type: Release
cycle: 3.5.2.post1
latest: 3.5.2.post1
lts: false
name: protobuf-3.5.2.post1
product: protobuf
registry_source: https://pypi.org/project/protobuf/3.5.2.post1/
released:
  __type: date
  value: 2016-09-27
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/protobuf-3.9.0]]"
RELEASE_OF:
  - "[[Product/protobuf]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/protobuf/3.5.2.post1/
    spec: six 1.11–1.17 (>=1.9)
    target: "[[Product/six]]"
---

protobuf 3.5.2.post1, latest patch 3.5.2.post1, released 2016-09-27.
