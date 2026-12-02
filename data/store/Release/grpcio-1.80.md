---
type: Release
cycle: "1.80"
latest: 1.80.1
lts: false
name: grpcio-1.80
product: grpcio
registry_source: https://pypi.org/project/grpcio/1.80.1/
released:
  __type: date
  value: 2026-03-30
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.80.1/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/grpcio-1.81]]"
RELEASE_OF:
  - "[[Product/grpcio]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.80.1/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.80.1/
    spec: typing-extensions 4.12–4.16 (~=4.12)
    target: "[[Product/typing-extensions]]"
---

grpcio 1.80, latest patch 1.80.1, released 2026-03-30.
