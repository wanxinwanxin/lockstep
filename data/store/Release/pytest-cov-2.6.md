---
type: Release
cycle: "2.6"
latest: 2.6.1
lts: false
name: pytest-cov-2.6
needs:
  - coverage>=4.4
product: pytest-cov
registry_source: https://pypi.org/project/pytest-cov/2.6.1/
released:
  __type: date
  value: 2018-09-03
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-3.10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-4]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/pytest-cov-2.7]]"
RELEASE_OF:
  - "[[Product/pytest-cov]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-cov/2.6.1/
    spec: pytest 3.10.1–4 (>=3.6)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-cov/2.6.1/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-5]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-6.1.2]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-6.2.5]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=3.6, written when 4.x was the newest
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-cov/2.6.1/
    target: "[[Release/python-3.9]]"
---

pytest-cov 2.6, latest patch 2.6.1, released 2018-09-03.
