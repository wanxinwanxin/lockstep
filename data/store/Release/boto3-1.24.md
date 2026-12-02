---
type: Release
cycle: "1.24"
latest: 1.24.96
lts: false
name: boto3-1.24
product: boto3
registry_source: https://pypi.org/project/boto3/1.24.96/
released:
  __type: date
  value: 2022-05-31
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/botocore-1.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/s3transfer-0.6]]"
NEXT:
  - "[[Release/boto3-1.25]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    spec: botocore 1.27 (<1.28.0,>=1.27.96)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.24.96/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.24.96/
    spec: s3transfer 0.6 (<0.7.0,>=0.6.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/boto3/1.24.96/
    target: "[[Release/python-3.15]]"
---

boto3 1.24, latest patch 1.24.96, released 2022-05-31.
