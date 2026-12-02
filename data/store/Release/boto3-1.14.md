---
type: Release
cycle: "1.14"
latest: 1.14.63
lts: false
name: boto3-1.14
product: boto3
registry_source: https://pypi.org/project/boto3/1.14.63/
released:
  __type: date
  value: 2020-06-10
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/botocore-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/s3transfer-0.3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/s3transfer-0.3.7]]"
NEXT:
  - "[[Release/boto3-1.15]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    spec: botocore 1.17 (<1.18.0,>=1.17.63)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.14.63/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.14.63/
    spec: s3transfer 0.3.6–0.3.7 (<0.4.0,>=0.3.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.14.63/
    target: "[[Release/python-3.9]]"
---

boto3 1.14, latest patch 1.14.63, released 2020-06-10.
