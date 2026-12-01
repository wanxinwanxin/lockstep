---
type: Release
cycle: "1.4"
latest: 1.4.6
lts: false
name: mysqlclient-1.4
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/1.4.6/
released:
  __type: date
  value: 2019-01-18
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/mysqlclient-2.0]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/1.4.6/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

mysqlclient 1.4, latest patch 1.4.6, released 2019-01-18.
