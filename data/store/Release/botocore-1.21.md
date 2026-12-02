---
type: Release
cycle: "1.21"
latest: 1.21.65
lts: false
name: botocore-1.21
product: botocore
registry_source: https://pypi.org/project/botocore/1.21.65/
released:
  __type: date
  value: 2021-07-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/urllib3-1.25.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/urllib3-1.26.9]]"
NEXT:
  - "[[Release/botocore-1.22]]"
RELEASE_OF:
  - "[[Product/botocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.21.65/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    spec: python-dateutil 2.6–2.9 (<3.0.0,>=2.1)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.21.65/
    spec: urllib3 1.25.7–1.26.20 (<1.27,>=1.25.4)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.21.65/
    target: "[[Release/python-3.15]]"
---

botocore 1.21, latest patch 1.21.65, released 2021-07-15.
