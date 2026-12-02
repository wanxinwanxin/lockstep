---
type: Release
cycle: "10"
latest: 10.2.0
lts: false
name: importlib-metadata-10
needs:
  - lazy-importer>=0.1; python_version < "3.15"
product: importlib-metadata
registry_source: https://pypi.org/project/importlib-metadata/10.2.0/
released:
  __type: date
  value: 2026-10-23
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/python-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/zipp-3.20.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/zipp-3.23.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    target: "[[Release/zipp-4]]"
RELEASE_OF:
  - "[[Product/importlib-metadata]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/10.2.0/
    spec: zipp 3.20.2–4 (>=3.20)
    target: "[[Product/zipp]]"
---

importlib-metadata 10, latest patch 10.2.0, released 2026-10-23.
