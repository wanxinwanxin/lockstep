---
type: Release
cycle: "1.83"
latest: 1.83.2
lts: false
name: grpcio-1.83
product: grpcio
registry_source: https://pypi.org/project/grpcio/1.83.2/
released:
  __type: date
  value: 2026-07-23
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.83.2/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/grpcio-1.84]]"
RELEASE_OF:
  - "[[Product/grpcio]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/grpcio/1.83.2/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/grpcio/1.83.2/
    spec: typing-extensions 4.12–4.16 (~=4.12)
    target: "[[Product/typing-extensions]]"
---

grpcio 1.83, latest patch 1.83.2, released 2026-07-23.
