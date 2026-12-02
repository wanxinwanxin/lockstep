---
type: Release
cycle: "1.11"
latest: 1.11.17
lts: false
name: boto3-1.11
product: boto3
registry_source: https://pypi.org/project/boto3/1.11.17/
released:
  __type: date
  value: 2020-01-10
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/botocore-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/s3transfer-0.3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/s3transfer-0.3.7]]"
NEXT:
  - "[[Release/boto3-1.12]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    spec: botocore 1.14 (<1.15.0,>=1.14.17)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.11.17/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.11.17/
    spec: s3transfer 0.3.6–0.3.7 (<0.4.0,>=0.3.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.11.17/
    target: "[[Release/python-3.9]]"
---

boto3 1.11, latest patch 1.11.17, released 2020-01-10.
