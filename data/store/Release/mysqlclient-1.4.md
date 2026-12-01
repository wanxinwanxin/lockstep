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
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/mysqlclient-2.0.1]]"
RELEASE_OF:
  - "[[Product/mysqlclient]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/mysqlclient/1.4.6/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/mysqlclient/1.4.6/
    target: "[[Release/python-3.9]]"
---

mysqlclient 1.4, latest patch 1.4.6, released 2019-01-18.
