---
type: Release
cycle: "9"
latest: 9.2.0
lts: false
name: pytest-9
needs:
  - exceptiongroup>=1; python_version < "3.11"
  - tomli>=2; python_version < "3.11"
product: pytest
registry_source: https://pypi.org/project/pytest/9.2.0/
released:
  __type: date
  value: 2025-11-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/iniconfig-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/iniconfig-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/iniconfig-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/iniconfig-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/packaging-24.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/packaging-24.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/packaging-25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/packaging-26.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/packaging-26.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/packaging-26.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pluggy-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pluggy-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pygments-2.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pygments-2.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pygments-2.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pygments-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pygments-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pygments-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/pygments-2.21]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/9.2.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/pytest]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    spec: iniconfig 2.0–2.3 (>=2)
    target: "[[Product/iniconfig]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    spec: packaging 24.0–26.4 (>=24)
    target: "[[Product/packaging]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    spec: pluggy 1.6–1.7 (<2,>=1.6)
    target: "[[Product/pluggy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/9.2.0/
    spec: Pygments 2.15–2.21 (>=2.15)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/9.2.0/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

pytest 9, latest patch 9.2.0, released 2025-11-08.
