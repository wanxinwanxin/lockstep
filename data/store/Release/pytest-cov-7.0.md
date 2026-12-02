---
type: Release
cycle: "7.0"
latest: 7.0.0
lts: false
name: pytest-cov-7.0
needs:
  - coverage>=7.10.6
product: pytest-cov
registry_source: https://pypi.org/project/pytest-cov/7.0.0/
released:
  __type: date
  value: 2025-09-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pluggy-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pluggy-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pluggy-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pluggy-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pluggy-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pluggy-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pytest-7.0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pytest-7.4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pytest-8.2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pytest-8.3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pytest-8.4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-cov-7.1]]"
RELEASE_OF:
  - "[[Product/pytest-cov]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    spec: pluggy 1.2–1.7 (>=1.2)
    target: "[[Product/pluggy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/7.0.0/
    spec: pytest 7.0.1–8.4.2 (>=7)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/7.0.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pytest >=7, written when 8.x was the newest
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pytest-cov/7.0.0/
    target: "[[Release/python-3.15]]"
---

pytest-cov 7.0, latest patch 7.0.0, released 2025-09-09.
