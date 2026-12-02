---
type: Release
cycle: "5"
latest: 5.28.8
lts: false
name: neo4j-5
product: neo4j
registry_source: https://pypi.org/project/neo4j/5.28.8/
released:
  __type: date
  value: 2022-09-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/neo4j-6]]"
RELEASE_OF:
  - "[[Product/neo4j]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/neo4j/5.28.8/
    spec: Python 3.7–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/5.28.8/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/neo4j/5.28.8/
    target: "[[Release/python-3.15]]"
---

neo4j 5, latest patch 5.28.8, released 2022-09-09.
