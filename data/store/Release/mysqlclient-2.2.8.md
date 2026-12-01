---
type: Release
cycle: 2.2.8
latest: 2.2.8
lts: false
name: mysqlclient-2.2.8
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/2.2.8/
released:
  __type: date
  value: 2026-02-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.8/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.8/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.8/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.8/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.8/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/mysqlclient-2.3]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.8/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/mysqlclient/2.2.8/
    target: "[[Release/python-3.15]]"
---

mysqlclient 2.2.8, latest patch 2.2.8, released 2026-02-10.
