---
type: Release
cycle: "2.11"
latest: 2.11.1
lts: false
name: pytest-cov-2.11
needs:
  - coverage>=5.2.1
product: pytest-cov
registry_source: https://pypi.org/project/pytest-cov/2.11.1/
released:
  __type: date
  value: 2021-01-18
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-6.1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-6.2.5]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pytest-cov-2.12]]"
RELEASE_OF:
  - "[[Product/pytest-cov]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.11.1/
    spec: pytest 4–6.2.5 (>=4.6)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.11.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=4.6, written when 6.x was the newest
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.11.1/
    target: "[[Release/python-3.9]]"
---

pytest-cov 2.11, latest patch 2.11.1, released 2021-01-18.
