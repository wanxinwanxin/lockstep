---
type: Release
cycle: "1.7"
latest: 1.7.84
lts: false
name: boto3-1.7
product: boto3
registry_source: https://pypi.org/project/boto3/1.7.84/
released:
  __type: date
  value: 2018-04-04
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/botocore-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/s3transfer-0.1]]"
NEXT:
  - "[[Release/boto3-1.8]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.7.84/
    spec: botocore 1.10 (<1.11.0,>=1.10.84)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.7.84/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.7.84/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.7.84/
    spec: s3transfer 0.1 (<0.2.0,>=0.1.10)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/boto3/1.7.84/
    target: "[[Release/python-3.9]]"
---

boto3 1.7, latest patch 1.7.84, released 2018-04-04.
