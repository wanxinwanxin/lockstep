---
type: Release
cycle: 1.7.0
latest: 1.7.0
lts: false
name: importlib-metadata-1.7.0
needs:
  - configparser>=3.5; python_version < "3"
  - contextlib2; python_version < "3"
  - pathlib2; python_version < "3"
product: importlib-metadata
registry_source: https://pypi.org/project/importlib-metadata/1.7.0/
released:
  __type: date
  value: 2019-12-05
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-3.15.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-3.20.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-3.23.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-3.6.0]]"
NEXT:
  - "[[Release/importlib-metadata-2]]"
RELEASE_OF:
  - "[[Product/importlib-metadata]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    spec: zipp 0–3.23.1 (>=0.5)
    target: "[[Product/zipp]]"
UNDECLARED:
  - declared: zipp >=0.5, written when 3.x was the newest
    source: https://pypi.org/project/importlib-metadata/1.7.0/
    target: "[[Release/zipp-4]]"
---

importlib-metadata 1.7.0, latest patch 1.7.0, released 2019-12-05.
