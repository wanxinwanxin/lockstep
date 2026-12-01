---
type: Release
cycle: "2.1"
latest: 2.1.1
lts: false
name: mysqlclient-2.1
product: mysqlclient
registry_source: https://pypi.org/project/mysqlclient/2.1.1/
released:
  __type: date
  value: 2021-11-18
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/mysqlclient-2.2.7]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/2.1.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/mysqlclient/2.1.1/
    target: "[[Release/python-3.15]]"
---

mysqlclient 2.1, latest patch 2.1.1, released 2021-11-18.
