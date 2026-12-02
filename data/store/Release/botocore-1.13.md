---
type: Release
cycle: "1.13"
latest: 1.13.50
lts: false
name: botocore-1.13
needs:
  - docutils<0.16,>=0.10
  - ordereddict==1.1; python_version == "2.6"
  - simplejson==3.3.0; python_version == "2.6"
product: botocore
registry_source: https://pypi.org/project/botocore/1.13.50/
released:
  __type: date
  value: 2019-10-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/urllib3-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/urllib3-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/urllib3-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/urllib3-1.25.7]]"
NEXT:
  - "[[Release/botocore-1.14]]"
RELEASE_OF:
  - "[[Product/botocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.13.50/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    spec: python-dateutil 2.6–2.9 (<2.7.0,>=2.1 or <3.0.0,>=2.1)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.13.50/
    spec: urllib3 1.22–1.25.11 (<1.23,>=1.20 or <1.24,>=1.20 or <1.26,>=1.20 or <1.26,>=1.20)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/botocore/1.13.50/
    target: "[[Release/python-3.9]]"
---

botocore 1.13, latest patch 1.13.50, released 2019-10-22.
