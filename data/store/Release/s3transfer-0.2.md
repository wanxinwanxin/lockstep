---
type: Release
cycle: "0.2"
latest: 0.2.1
lts: false
name: s3transfer-0.2
needs:
  - futures<4.0.0,>=2.2.0; python_version == "2.6" or python_version == "2.7"
product: s3transfer
registry_source: https://pypi.org/project/s3transfer/0.2.1/
released:
  __type: date
  value: 2019-02-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.32]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.34]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.35]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.36]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.37]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.38]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.39]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.40]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.41]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.43]]"
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/botocore-1.44]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/s3transfer-0.3.6]]"
RELEASE_OF:
  - "[[Product/s3transfer]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/s3transfer/0.2.1/
    spec: botocore 1.12–1.44 (<2.0.0,>=1.12.36)
    target: "[[Product/botocore]]"
  - evidence: classifier
    source: https://pypi.org/project/s3transfer/0.2.1/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/s3transfer/0.2.1/
    target: "[[Release/python-3.9]]"
---

s3transfer 0.2, latest patch 0.2.1, released 2019-02-06.
