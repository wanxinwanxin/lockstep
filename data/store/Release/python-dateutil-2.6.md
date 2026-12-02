---
type: Release
cycle: "2.6"
latest: 2.6.1
lts: false
name: python-dateutil-2.6
product: python-dateutil
registry_source: https://pypi.org/project/python-dateutil/2.6.1/
released:
  __type: date
  value: 2016-11-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/python-dateutil-2.7]]"
RELEASE_OF:
  - "[[Product/python-dateutil]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/2.6.1/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.6.1/
    spec: six 1.11–1.17 (>=1.5)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/python-dateutil/2.6.1/
    target: "[[Release/python-3.9]]"
---

python-dateutil 2.6, latest patch 2.6.1, released 2016-11-08.
