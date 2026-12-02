---
type: Release
cycle: "1.33"
latest: 1.33.2
lts: false
name: grpcio-1.33
needs:
  - enum34>=1.0.4; python_version < "3.4"
  - futures>=2.2.0; python_version < "3.2"
product: grpcio
registry_source: https://pypi.org/project/grpcio/1.33.2/
released:
  __type: date
  value: 2020-10-21
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/grpcio-1.34]]"
RELEASE_OF:
  - "[[Product/grpcio]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.33.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.33.2/
    spec: six 1.11–1.17 (>=1.5.2)
    target: "[[Product/six]]"
---

grpcio 1.33, latest patch 1.33.2, released 2020-10-21.
