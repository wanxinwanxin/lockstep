---
type: Release
cycle: "1.12"
latest: 1.12.49
lts: false
name: boto3-1.12
product: boto3
registry_source: https://pypi.org/project/boto3/1.12.49/
released:
  __type: date
  value: 2020-02-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/botocore-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/s3transfer-0.3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/s3transfer-0.3.7]]"
NEXT:
  - "[[Release/boto3-1.13]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    spec: botocore 1.15 (<1.16.0,>=1.15.49)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.12.49/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.12.49/
    spec: s3transfer 0.3.6–0.3.7 (<0.4.0,>=0.3.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.12.49/
    target: "[[Release/python-3.9]]"
---

boto3 1.12, latest patch 1.12.49, released 2020-02-14.
