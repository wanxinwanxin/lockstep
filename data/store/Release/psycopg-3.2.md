---
type: Release
cycle: "3.2"
latest: 3.2.13
lts: false
name: psycopg-3.2
product: psycopg
registry_source: https://pypi.org/project/psycopg/3.2.13/
released:
  __type: date
  value: 2024-06-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/psycopg-3.3]]"
RELEASE_OF:
  - "[[Product/psycopg]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.2.13/
    spec: Python 3.8–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/psycopg/3.2.13/
    target: "[[Release/python-3.15]]"
---

psycopg 3 3.2, latest patch 3.2.13, released 2024-06-30.
