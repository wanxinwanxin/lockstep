---
type: Release
cycle: "3.0"
latest: 3.0.18
lts: false
name: psycopg-3.0
needs:
  - backports-zoneinfo>=0.2.0; python_version < "3.9"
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
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/psycopg-3.1]]"
RELEASE_OF:
  - "[[Product/psycopg]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/psycopg/3.0.18/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/psycopg/3.0.18/
    spec: typing-extensions 3.10–4.16 (>=3.10)
    target: "[[Product/typing-extensions]]"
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
