---
type: Release
cycle: "2"
latest: 2.1.3
lts: false
name: importlib-metadata-2
needs:
  - configparser>=3.5; python_version < "3"
  - contextlib2; python_version < "3"
  - pathlib2; python_version < "3"
product: importlib-metadata
registry_source: https://pypi.org/project/importlib-metadata/2.1.3/
released:
  __type: date
  value: 2020-09-22
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-3.15.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-3.20.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-3.23.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-3.6.0]]"
NEXT:
  - "[[Release/importlib-metadata-3]]"
RELEASE_OF:
  - "[[Product/importlib-metadata]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    spec: zipp 0–3.23.1 (>=0.5)
    target: "[[Product/zipp]]"
UNDECLARED:
  - declared: zipp >=0.5, written when 3.x was the newest
    source: https://pypi.org/project/importlib-metadata/2.1.3/
    target: "[[Release/zipp-4]]"
---

importlib-metadata 2, latest patch 2.1.3, released 2020-09-22.
