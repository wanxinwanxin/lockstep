---
type: Release
cycle: 2.9.12
latest: 2.9.12
lts: false
name: psycopg2-2.9.12
product: psycopg2
registry_source: https://pypi.org/project/psycopg2/2.9.12/
released:
  __type: date
  value: 2025-10-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/psycopg2/2.9.12/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg2/2.9.12/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg2/2.9.12/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg2/2.9.12/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg2/2.9.12/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/psycopg2/2.9.12/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/psycopg2-2.9.13]]"
RELEASE_OF:
  - "[[Product/psycopg2]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/psycopg2/2.9.12/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/psycopg2/2.9.12/
    target: "[[Release/python-3.15]]"
---

psycopg2 (source build) 2.9.12, latest patch 2.9.12, released 2025-10-10.
