---
type: Release
cycle: "2.0"
latest: 2.0.3
lts: false
name: mysqlclient-2.0
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/2.0.3/
released:
  __type: date
  value: 2020-07-02
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.0.3/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/mysqlclient-2.1.0]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.0.3/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
---

mysqlclient 2.0, latest patch 2.0.3, released 2020-07-02.
