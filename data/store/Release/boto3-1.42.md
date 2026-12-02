---
type: Release
cycle: "1.42"
latest: 1.42.97
lts: false
name: boto3-1.42
product: boto3
registry_source: https://pypi.org/project/boto3/1.42.97/
released:
  __type: date
  value: 2025-12-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/botocore-1.42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/s3transfer-0.16]]"
NEXT:
  - "[[Release/boto3-1.43]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    spec: botocore 1.42 (<1.43.0,>=1.42.97)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.42.97/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.42.97/
    spec: s3transfer 0.16 (<0.17.0,>=0.16.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/boto3/1.42.97/
    target: "[[Release/python-3.15]]"
---

boto3 1.42, latest patch 1.42.97, released 2025-12-01.
