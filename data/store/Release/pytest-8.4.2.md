---
type: Release
cycle: 8.4.2
latest: 8.4.2
lts: false
name: pytest-8.4.2
needs:
  - exceptiongroup>=1; python_version < "3.11"
  - tomli>=1; python_version < "3.11"
product: pytest
registry_source: https://pypi.org/project/pytest/8.4.2/
released:
  __type: date
  value: 2025-06-02
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/iniconfig-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/iniconfig-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/iniconfig-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/iniconfig-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/iniconfig-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/iniconfig-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-24.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-24.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pluggy-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pluggy-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pluggy-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/pygments-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-9]]"
RELEASE_OF:
  - "[[Product/pytest]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    spec: iniconfig 1.0–2.3 (>=1)
    target: "[[Product/iniconfig]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    spec: packaging 20–25 (>=20)
    target: "[[Product/packaging]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    spec: pluggy 1.5–1.7 (<2,>=1.5)
    target: "[[Product/pluggy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/8.4.2/
    spec: Pygments 2.7–2.21 (>=2.7.2)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/8.4.2/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: packaging >=20, written when 25.x was the newest
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging >=20, written when 25.x was the newest
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging >=20, written when 25.x was the newest
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/packaging-26.4]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pytest/8.4.2/
    target: "[[Release/python-3.15]]"
---

pytest 8.4.2, latest patch 8.4.2, released 2025-06-02.
