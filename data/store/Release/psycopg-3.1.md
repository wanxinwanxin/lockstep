---
type: Release
cycle: "3.1"
latest: 3.1.20
lts: false
name: psycopg-3.1
needs:
  - backports-zoneinfo>=0.2.0; python_version < "3.9"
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
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/psycopg-3.2]]"
RELEASE_OF:
  - "[[Product/psycopg]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.1.20/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.1.20/
    spec: typing-extensions 4.1–4.16 (>=4.1)
    target: "[[Product/typing-extensions]]"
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
