---
type: Release
cycle: "2.3"
latest: 2.3.2
lts: false
name: mysqlclient-2.3
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/2.3.2/
released:
  __type: date
  value: 2026-09-14
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.3.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.3.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.3.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.3.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.3.2/
    target: "[[Release/python-3.14]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.3.2/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/mysqlclient/2.3.2/
    target: "[[Release/python-3.15]]"
---

mysqlclient 2.3, latest patch 2.3.2, released 2026-09-14.
