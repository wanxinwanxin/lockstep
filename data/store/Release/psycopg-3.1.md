---
type: Release
cycle: "3.1"
latest: 3.1.20
lts: false
name: psycopg-3.1
product: psycopg
registry_source: https://pypi.org/project/psycopg/3.1.20/
released:
  __type: date
  value: 2022-08-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/psycopg-3.2]]"
RELEASE_OF:
  - "[[Product/psycopg]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/python-3.15]]"
---

psycopg 3 3.1, latest patch 3.1.20, released 2022-08-30.
