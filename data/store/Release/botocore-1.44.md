---
type: Release
cycle: "1.44"
latest: 1.44.17
lts: false
name: botocore-1.44
product: botocore
registry_source: https://pypi.org/project/botocore/1.44.17/
released:
  __type: date
  value: 2026-11-10
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-1.25.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-1.26.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/urllib3-2.8]]"
RELEASE_OF:
  - "[[Product/botocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.44.17/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    spec: python-dateutil 2.6–2.9 (<3.0.0,>=2.1)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.44.17/
    spec: urllib3 1.25.7–2.8 (!=2.2.0,<3,>=1.25.4)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/botocore/1.44.17/
    target: "[[Release/python-3.15]]"
---

botocore 1.44, latest patch 1.44.17, released 2026-11-10.
