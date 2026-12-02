---
type: Release
cycle: "1.10"
latest: 1.10.50
lts: false
name: boto3-1.10
product: boto3
registry_source: https://pypi.org/project/boto3/1.10.50/
released:
  __type: date
  value: 2019-10-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/botocore-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/s3transfer-0.2]]"
NEXT:
  - "[[Release/boto3-1.11]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.10.50/
    spec: botocore 1.13 (<1.14.0,>=1.13.50)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.10.50/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.10.50/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.10.50/
    spec: s3transfer 0.2 (<0.3.0,>=0.2.0)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.10.50/
    target: "[[Release/python-3.9]]"
---

boto3 1.10, latest patch 1.10.50, released 2019-10-22.
