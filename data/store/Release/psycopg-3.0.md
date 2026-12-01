---
type: Release
cycle: "3.0"
latest: 3.0.18
lts: false
name: psycopg-3.0
product: psycopg
registry_source: https://pypi.org/project/psycopg/3.0.18/
released:
  __type: date
  value: 2021-10-12
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/psycopg-3.1]]"
RELEASE_OF:
  - "[[Product/psycopg]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.0.18/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/python-3.15]]"
---

psycopg 3 3.0, latest patch 3.0.18, released 2021-10-12.
