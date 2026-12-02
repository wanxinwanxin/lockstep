---
type: Release
cycle: "2.9"
latest: 2.9.0
lts: false
name: pytest-cov-2.9
needs:
  - coverage>=4.4
product: pytest-cov
registry_source: https://pypi.org/project/pytest-cov/2.9.0/
released:
  __type: date
  value: 2020-05-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-3.10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-5]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/pytest-cov-2.10]]"
RELEASE_OF:
  - "[[Product/pytest-cov]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.9.0/
    spec: pytest 3.10.1–5 (>=3.6)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.9.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-6.1.2]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-6.2.5]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=3.6, written when 5.x was the newest
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/pytest-cov/2.9.0/
    target: "[[Release/python-3.9]]"
---

pytest-cov 2.9, latest patch 2.9.0, released 2020-05-22.
