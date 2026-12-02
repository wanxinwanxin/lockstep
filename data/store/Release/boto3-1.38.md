---
type: Release
cycle: "1.38"
latest: 1.38.46
lts: false
name: boto3-1.38
product: boto3
registry_source: https://pypi.org/project/boto3/1.38.46/
released:
  __type: date
  value: 2025-04-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/botocore-1.38]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/s3transfer-0.13]]"
NEXT:
  - "[[Release/boto3-1.39]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    spec: botocore 1.38 (<1.39.0,>=1.38.46)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.38.46/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.38.46/
    spec: s3transfer 0.13 (<0.14.0,>=0.13.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/boto3/1.38.46/
    target: "[[Release/python-3.15]]"
---

boto3 1.38, latest patch 1.38.46, released 2025-04-22.
