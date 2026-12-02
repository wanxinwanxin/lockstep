---
type: Release
cycle: "5.8"
latest: 5.8.0
lts: false
name: psutil-5.8
product: psutil
registry_source: https://pypi.org/project/psutil/5.8.0/
released:
  __type: date
  value: 2020-12-19
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/psutil/5.8.0/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/psutil/5.8.0/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/psutil/5.8.0/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/psutil/5.8.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/psutil-5.9]]"
RELEASE_OF:
  - "[[Product/psutil]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/psutil/5.8.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

psutil 5.8, latest patch 5.8.0, released 2020-12-19.
