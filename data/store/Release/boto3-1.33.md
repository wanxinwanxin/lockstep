---
type: Release
cycle: "1.33"
latest: 1.33.13
lts: false
name: boto3-1.33
product: boto3
registry_source: https://pypi.org/project/boto3/1.33.13/
released:
  __type: date
  value: 2023-11-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/botocore-1.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/s3transfer-0.8]]"
NEXT:
  - "[[Release/boto3-1.34]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    spec: botocore 1.33 (<1.34.0,>=1.33.13)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.33.13/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.33.13/
    spec: s3transfer 0.8 (<0.9.0,>=0.8.2)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/boto3/1.33.13/
    target: "[[Release/python-3.15]]"
---

boto3 1.33, latest patch 1.33.13, released 2023-11-27.
