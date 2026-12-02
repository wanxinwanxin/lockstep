---
type: Release
cycle: "3.0"
latest: 3.0.0
lts: false
name: pytest-cov-3.0
needs:
  - coverage>=5.2.1
product: pytest-cov
registry_source: https://pypi.org/project/pytest-cov/3.0.0/
released:
  __type: date
  value: 2021-10-04
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-6.1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-6.2.5]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-cov-4.0]]"
RELEASE_OF:
  - "[[Product/pytest-cov]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/3.0.0/
    spec: pytest 4–6.2.5 (>=4.6)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/3.0.0/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/pytest-cov/3.0.0/
    target: "[[Release/python-3.15]]"
---

pytest-cov 3.0, latest patch 3.0.0, released 2021-10-04.
