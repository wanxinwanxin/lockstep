---
type: Release
cycle: "6"
latest: 6.4.1
lts: false
name: neo4j-6
product: neo4j
registry_source: https://pypi.org/project/neo4j/6.4.1/
released:
  __type: date
  value: 2025-09-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    target: "[[Release/pytz-2026]]"
RELEASE_OF:
  - "[[Product/neo4j]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/neo4j/6.4.1/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/neo4j/6.4.1/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
---

neo4j 6, latest patch 6.4.1, released 2025-09-30.
