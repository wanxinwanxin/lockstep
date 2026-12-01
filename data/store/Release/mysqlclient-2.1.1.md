---
type: Release
cycle: 2.1.1
latest: 2.1.1
lts: false
name: mysqlclient-2.1.1
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/2.1.1/
released:
  __type: date
  value: 2022-06-22
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/mysqlclient-2.2.4]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/mysqlclient/2.1.1/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
---

mysqlclient 2.1.1, latest patch 2.1.1, released 2022-06-22.
