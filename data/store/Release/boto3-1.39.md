---
type: Release
cycle: "1.39"
latest: 1.39.17
lts: false
name: boto3-1.39
product: boto3
registry_source: https://pypi.org/project/boto3/1.39.17/
released:
  __type: date
  value: 2025-06-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/botocore-1.39]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/s3transfer-0.13]]"
NEXT:
  - "[[Release/boto3-1.40]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    spec: botocore 1.39 (<1.40.0,>=1.39.17)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.39.17/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.39.17/
    spec: s3transfer 0.13 (<0.14.0,>=0.13.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/boto3/1.39.17/
    target: "[[Release/python-3.15]]"
---

boto3 1.39, latest patch 1.39.17, released 2025-06-30.
