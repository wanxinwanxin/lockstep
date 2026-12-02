---
type: Release
cycle: "0.19"
latest: 0.19.3
lts: false
name: s3transfer-0.19
product: s3transfer
registry_source: https://pypi.org/project/s3transfer/0.19.3/
released:
  __type: date
  value: 2026-06-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.37]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.38]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.39]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.40]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.41]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.43]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/botocore-1.44]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/python-3.14]]"
RELEASE_OF:
  - "[[Product/s3transfer]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.19.3/
    spec: botocore 1.37–1.44 (<2.0a.0,>=1.37.4)
    target: "[[Product/botocore]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.19.3/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/s3transfer/0.19.3/
    target: "[[Release/python-3.15]]"
---

s3transfer 0.19, latest patch 0.19.3, released 2026-06-16.
