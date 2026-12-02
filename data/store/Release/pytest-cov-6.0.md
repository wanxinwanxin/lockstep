---
type: Release
cycle: "6.0"
latest: 6.0.0
lts: false
name: pytest-cov-6.0
needs:
  - coverage>=7.5
product: pytest-cov
registry_source: https://pypi.org/project/pytest-cov/6.0.0/
released:
  __type: date
  value: 2024-10-29
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-6.1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-6.2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-7.0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-7.4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-8.2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-8.3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-8.4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-cov-6.1]]"
RELEASE_OF:
  - "[[Product/pytest-cov]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/6.0.0/
    spec: pytest 4–8.4.2 (>=4.6)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/6.0.0/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pytest >=4.6, written when 8.x was the newest
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pytest-cov/6.0.0/
    target: "[[Release/python-3.15]]"
---

pytest-cov 6.0, latest patch 6.0.0, released 2024-10-29.
