---
type: Release
cycle: "1.13"
latest: 1.13.26
lts: false
name: boto3-1.13
product: boto3
registry_source: https://pypi.org/project/boto3/1.13.26/
released:
  __type: date
  value: 2020-04-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/botocore-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/s3transfer-0.3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/s3transfer-0.3.7]]"
NEXT:
  - "[[Release/boto3-1.14]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    spec: botocore 1.16 (<1.17.0,>=1.16.26)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.13.26/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.13.26/
    spec: s3transfer 0.3.6–0.3.7 (<0.4.0,>=0.3.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/boto3/1.13.26/
    target: "[[Release/python-3.9]]"
---

boto3 1.13, latest patch 1.13.26, released 2020-04-30.
