---
type: Release
cycle: "1.44"
latest: 1.44.17
lts: false
name: boto3-1.44
product: boto3
registry_source: https://pypi.org/project/boto3/1.44.17/
released:
  __type: date
  value: 2026-11-10
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/botocore-1.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/s3transfer-0.19]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    spec: botocore 1.44 (<1.45.0,>=1.44.17)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.44.17/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.44.17/
    spec: s3transfer 0.19 (<0.20.0,>=0.19.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/boto3/1.44.17/
    target: "[[Release/python-3.15]]"
---

boto3 1.44, latest patch 1.44.17, released 2026-11-10.
