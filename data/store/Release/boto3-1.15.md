---
type: Release
cycle: "1.15"
latest: 1.15.18
lts: false
name: boto3-1.15
product: boto3
registry_source: https://pypi.org/project/boto3/1.15.18/
released:
  __type: date
  value: 2020-09-17
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/botocore-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/s3transfer-0.3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/s3transfer-0.3.7]]"
NEXT:
  - "[[Release/boto3-1.16]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    spec: botocore 1.18 (<1.19.0,>=1.18.18)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.15.18/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.15.18/
    spec: s3transfer 0.3.6–0.3.7 (<0.4.0,>=0.3.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.15.18/
    target: "[[Release/python-3.9]]"
---

boto3 1.15, latest patch 1.15.18, released 2020-09-17.
