---
type: Release
cycle: 2.1.0
latest: 2.1.0
lts: false
name: mysqlclient-2.1.0
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/2.1.0/
released:
  __type: date
  value: 2021-11-18
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.0/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/mysqlclient-2.1.1]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.0/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

mysqlclient 2.1.0, latest patch 2.1.0, released 2021-11-18.
