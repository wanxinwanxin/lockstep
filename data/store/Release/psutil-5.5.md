---
type: Release
cycle: "5.5"
latest: 5.5.1
lts: false
name: psutil-5.5
product: psutil
registry_source: https://pypi.org/project/psutil/5.5.1/
released:
  __type: date
  value: 2019-01-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/psutil-5.6]]"
RELEASE_OF:
  - "[[Product/psutil]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/psutil/5.5.1/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/psutil/5.5.1/
    target: "[[Release/python-3.9]]"
---

psutil 5.5, latest patch 5.5.1, released 2019-01-23.
