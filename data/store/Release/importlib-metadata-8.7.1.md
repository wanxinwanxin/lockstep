---
type: Release
cycle: 8.7.1
latest: 8.7.1
lts: false
name: importlib-metadata-8.7.1
product: importlib-metadata
registry_source: https://pypi.org/project/importlib-metadata/8.7.1/
released:
  __type: date
  value: 2025-01-20
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/zipp-3.20.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/zipp-3.23.1]]"
NEXT:
  - "[[Release/importlib-metadata-8.9.0]]"
RELEASE_OF:
  - "[[Product/importlib-metadata]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    spec: Python 3.9–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    spec: zipp 3.20.2–3.23.1 (>=3.20)
    target: "[[Product/zipp]]"
UNDECLARED:
  - declared: zipp >=3.20, written when 3.x was the newest
    source: https://pypi.org/project/importlib-metadata/8.7.1/
    target: "[[Release/zipp-4]]"
---

importlib-metadata 8.7.1, latest patch 8.7.1, released 2025-01-20.
