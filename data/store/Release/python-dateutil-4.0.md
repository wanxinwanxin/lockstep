---
type: Release
cycle: "4.0"
latest: 4.0.0
lts: false
name: python-dateutil-4.0
product: python-dateutil
registry_source: https://pypi.org/project/python-dateutil/4.0.0/
released:
  __type: date
  value: 2026-11-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/python-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/tzdata-2020]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/tzdata-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/tzdata-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/tzdata-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/tzdata-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/tzdata-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/tzdata-2026]]"
RELEASE_OF:
  - "[[Product/python-dateutil]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/python-dateutil/4.0.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/python-dateutil/4.0.0/
    spec: tzdata 2020–2026 (any)
    target: "[[Product/tzdata]]"
---

python-dateutil 4.0, latest patch 4.0.0, released 2026-11-01.
