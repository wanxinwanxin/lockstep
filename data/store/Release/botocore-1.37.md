---
type: Release
cycle: "1.37"
latest: 1.37.38
lts: false
name: botocore-1.37
product: botocore
registry_source: https://pypi.org/project/botocore/1.37.38/
released:
  __type: date
  value: 2025-02-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-1.25.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-1.26.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/urllib3-2.8]]"
NEXT:
  - "[[Release/botocore-1.38]]"
RELEASE_OF:
  - "[[Product/botocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.37.38/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    spec: python-dateutil 2.6–2.9 (<3.0.0,>=2.1)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.37.38/
    spec: urllib3 1.25.7–2.8 (<1.27,>=1.25.4 or !=2.2.0,<3,>=1.25.4)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/botocore/1.37.38/
    target: "[[Release/python-3.15]]"
---

botocore 1.37, latest patch 1.37.38, released 2025-02-24.
