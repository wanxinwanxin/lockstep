---
type: Release
cycle: 1.75.5
latest: 1.75.5
lts: false
name: googleapis-common-protos-1.75.5
product: googleapis-common-protos
registry_source: https://pypi.org/project/googleapis-common-protos/1.75.5/
released:
  __type: date
  value: 2026-08-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/protobuf-6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/protobuf-7]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/googleapis-common-protos-1.76]]"
RELEASE_OF:
  - "[[Product/googleapis-common-protos]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    spec: protobuf 6–7 (<8.0.0,>=6.33.5)
    target: "[[Product/protobuf]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/googleapis-common-protos/1.75.5/
    target: "[[Release/python-3.15]]"
---

googleapis-common-protos 1.75.5, latest patch 1.75.5, released 2026-08-06.
