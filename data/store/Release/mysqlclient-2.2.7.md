---
type: Release
cycle: 2.2.7
latest: 2.2.7
lts: false
name: mysqlclient-2.2.7
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/2.2.7/
released:
  __type: date
  value: 2023-06-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/mysqlclient-2.2.8]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.2.7/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/mysqlclient/2.2.7/
    target: "[[Release/python-3.15]]"
---

mysqlclient 2.2.7, latest patch 2.2.7, released 2023-06-22.
