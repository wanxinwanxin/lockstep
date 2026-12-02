---
type: Release
cycle: "1.9"
latest: 1.9.23
lts: false
name: botocore-1.9
needs:
  - docutils>=0.10
  - ordereddict==1.1; python_version == "2.6"
  - simplejson==3.3.0; python_version == "2.6"
product: botocore
registry_source: https://pypi.org/project/botocore/1.9.23/
released:
  __type: date
  value: 2018-02-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/jmespath-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-dateutil-2.6]]"
NEXT:
  - "[[Release/botocore-1.10]]"
RELEASE_OF:
  - "[[Product/botocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.9.23/
    spec: jmespath 0.9–0.10 (<1.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: classifier
    source: https://pypi.org/project/botocore/1.9.23/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/botocore/1.9.23/
    spec: python-dateutil 2.6 (<2.7.0,>=2.1)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/botocore/1.9.23/
    target: "[[Release/python-3.9]]"
---

botocore 1.9, latest patch 1.9.23, released 2018-02-27.
