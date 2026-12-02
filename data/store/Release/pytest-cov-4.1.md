---
type: Release
cycle: "4.1"
latest: 4.1.0
lts: false
name: pytest-cov-4.1
needs:
  - coverage>=5.2.1
product: pytest-cov
registry_source: https://pypi.org/project/pytest-cov/4.1.0/
released:
  __type: date
  value: 2023-05-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-6.1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-6.2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-7.0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-7.4.4]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-cov-5.0]]"
RELEASE_OF:
  - "[[Product/pytest-cov]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/4.1.0/
    spec: pytest 4–7.4.4 (>=4.6)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/4.1.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pytest >=4.6, written when 7.x was the newest
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=4.6, written when 7.x was the newest
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=4.6, written when 7.x was the newest
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=4.6, written when 7.x was the newest
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pytest-cov/4.1.0/
    target: "[[Release/python-3.15]]"
---

pytest-cov 4.1, latest patch 4.1.0, released 2023-05-24.
