---
type: Release
cycle: "1.59"
latest: 1.59.1
lts: false
name: googleapis-common-protos-1.59
product: googleapis-common-protos
registry_source: https://pypi.org/project/googleapis-common-protos/1.59.1/
released:
  __type: date
  value: 2023-03-21
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/protobuf-3.20.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/protobuf-4]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/googleapis-common-protos-1.60]]"
RELEASE_OF:
  - "[[Product/googleapis-common-protos]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    spec: protobuf 3.20.3–4 (!=3.20.0,!=3.20.1,!=4.21.1,!=4.21.2,!=4.21.3,!=4.21.4,!=4.21.5,<5.0.0.dev0,>=3.19.5)
    target: "[[Product/protobuf]]"
  - evidence: classifier
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/googleapis-common-protos/1.59.1/
    target: "[[Release/python-3.15]]"
---

googleapis-common-protos 1.59, latest patch 1.59.1, released 2023-03-21.
