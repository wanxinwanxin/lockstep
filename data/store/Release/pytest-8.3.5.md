---
type: Release
cycle: 8.3.5
latest: 8.3.5
lts: false
name: pytest-8.3.5
needs:
  - exceptiongroup>=1.0.0rc8; python_version < "3.11"
  - tomli>=1; python_version < "3.11"
product: pytest
registry_source: https://pypi.org/project/pytest/8.3.5/
released:
  __type: date
  value: 2024-07-20
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/iniconfig-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/iniconfig-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/iniconfig-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/iniconfig-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/iniconfig-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/iniconfig-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-24.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-24.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/pluggy-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/pluggy-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/pluggy-1.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-8.4.2]]"
RELEASE_OF:
  - "[[Product/pytest]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    spec: iniconfig 1.0–2.3 (any)
    target: "[[Product/iniconfig]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    spec: packaging 16–24.2 (any)
    target: "[[Product/packaging]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.3.5/
    spec: pluggy 1.5–1.7 (<2,>=1.5)
    target: "[[Product/pluggy]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.3.5/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: packaging any, written when 24.x was the newest
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-25]]"
  - declared: packaging any, written when 24.x was the newest
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging any, written when 24.x was the newest
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging any, written when 24.x was the newest
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/packaging-26.4]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/pytest/8.3.5/
    target: "[[Release/python-3.15]]"
---

pytest 8.3.5, latest patch 8.3.5, released 2024-07-20.
