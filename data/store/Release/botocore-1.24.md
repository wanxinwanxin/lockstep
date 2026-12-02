---
type: Release
cycle: "1.24"
latest: 1.24.46
lts: false
name: botocore-1.24
product: botocore
registry_source: https://pypi.org/project/botocore/1.24.46/
released:
  __type: date
  value: 2022-02-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/jmespath-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/urllib3-1.25.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/urllib3-1.26.9]]"
NEXT:
  - "[[Release/botocore-1.25]]"
RELEASE_OF:
  - "[[Product/botocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.24.46/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    spec: python-dateutil 2.6–2.9 (<3.0.0,>=2.1)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.24.46/
    spec: urllib3 1.25.7–1.26.20 (<1.27,>=1.25.4)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/botocore/1.24.46/
    target: "[[Release/python-3.15]]"
---

botocore 1.24, latest patch 1.24.46, released 2022-02-14.
