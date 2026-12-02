---
type: Release
cycle: "1.6"
latest: 1.6.23
lts: false
name: boto3-1.6
product: boto3
registry_source: https://pypi.org/project/boto3/1.6.23/
released:
  __type: date
  value: 2018-02-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/botocore-1.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/s3transfer-0.1]]"
NEXT:
  - "[[Release/boto3-1.7]]"
RELEASE_OF:
  - "[[Product/boto3]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.6.23/
    spec: botocore 1.9 (<1.10.0,>=1.9.23)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.6.23/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/boto3/1.6.23/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/boto3/1.6.23/
    spec: s3transfer 0.1 (<0.2.0,>=0.1.10)
    target: "[[Product/s3transfer]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/boto3/1.6.23/
    target: "[[Release/python-3.9]]"
---

boto3 1.6, latest patch 1.6.23, released 2018-02-27.
