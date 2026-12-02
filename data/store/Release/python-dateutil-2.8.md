---
type: Release
cycle: "2.8"
latest: 2.8.2
lts: false
name: python-dateutil-2.8
product: python-dateutil
registry_source: https://pypi.org/project/python-dateutil/2.8.2/
released:
  __type: date
  value: 2019-02-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/python-dateutil-2.9]]"
RELEASE_OF:
  - "[[Product/python-dateutil]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/2.8.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/2.8.2/
    spec: six 1.11–1.17 (>=1.5)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.15]]"
---

python-dateutil 2.8, latest patch 2.8.2, released 2019-02-05.
