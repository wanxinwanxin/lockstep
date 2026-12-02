---
type: Release
cycle: "1.8"
latest: 1.8.6
lts: false
name: grpcio-1.8
needs:
  - enum34>=1.0.4
  - futures>=2.2.0
product: grpcio
registry_source: https://pypi.org/project/grpcio/1.8.6/
released:
  __type: date
  value: 2017-12-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-3.17.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-3.20.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-3.5.2.post1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-3.9.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-5.26.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-5.29.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/protobuf-7]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/grpcio-1.9]]"
RELEASE_OF:
  - "[[Product/grpcio]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    spec: protobuf 3.5.2.post1–7 (>=3.5.0.post1)
    target: "[[Product/protobuf]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.8.6/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.8.6/
    spec: six 1.11–1.17 (>=1.5.2)
    target: "[[Product/six]]"
---

grpcio 1.8, latest patch 1.8.6, released 2017-12-15.
