---
type: Release
cycle: "1.50"
latest: 1.50.0
lts: false
name: grpcio-1.50
needs:
  - enum34>=1.0.4; python_version < "3.4"
  - futures>=2.2.0; python_version < "3.2"
product: grpcio
registry_source: https://pypi.org/project/grpcio/1.50.0/
released:
  __type: date
  value: 2022-10-18
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/grpcio-1.51]]"
RELEASE_OF:
  - "[[Product/grpcio]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.50.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.50.0/
    spec: six 1.11–1.17 (>=1.5.2)
    target: "[[Product/six]]"
---

grpcio 1.50, latest patch 1.50.0, released 2022-10-18.
