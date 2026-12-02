---
type: Release
cycle: "1.70"
latest: 1.70.0
lts: false
name: googleapis-common-protos-1.70
product: googleapis-common-protos
registry_source: https://pypi.org/project/googleapis-common-protos/1.70.0/
released:
  __type: date
  value: 2025-04-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/protobuf-3.20.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/protobuf-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/protobuf-5.26.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/protobuf-5.29.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/protobuf-6]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/googleapis-common-protos-1.71]]"
RELEASE_OF:
  - "[[Product/googleapis-common-protos]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    spec: protobuf 3.20.3–6 (!=4.21.1,!=4.21.2,!=4.21.3,!=4.21.4,!=4.21.5,<7.0.0,>=3.20.2)
    target: "[[Product/protobuf]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    spec: Python 3.7–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/googleapis-common-protos/1.70.0/
    target: "[[Release/python-3.15]]"
---

googleapis-common-protos 1.70, latest patch 1.70.0, released 2025-04-14.
