---
type: Release
cycle: "0.12"
latest: 0.12.0
lts: false
name: s3transfer-0.12
product: s3transfer
registry_source: https://pypi.org/project/s3transfer/0.12.0/
released:
  __type: date
  value: 2025-04-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.37]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.38]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.39]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.40]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.41]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.43]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/botocore-1.44]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/s3transfer-0.13]]"
RELEASE_OF:
  - "[[Product/s3transfer]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.12.0/
    spec: botocore 1.37–1.44 (<2.0a.0,>=1.37.4)
    target: "[[Product/botocore]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.12.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/s3transfer/0.12.0/
    target: "[[Release/python-3.15]]"
---

s3transfer 0.12, latest patch 0.12.0, released 2025-04-22.
