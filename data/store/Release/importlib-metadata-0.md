---
type: Release
cycle: "0"
latest: "0.23"
lts: false
name: importlib-metadata-0
needs:
  - configparser>=3.5; python_version < "3"
  - contextlib2; python_version < "3"
  - pathlib2; python_version == "3.4.*" or python_version < "3"
product: importlib-metadata
registry_source: https://pypi.org/project/importlib-metadata/0.23/
released:
  __type: date
  value: 2018-05-17
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-0]]"
NEXT:
  - "[[Release/importlib-metadata-1.0.0]]"
RELEASE_OF:
  - "[[Product/importlib-metadata]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/importlib-metadata/0.23/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/importlib-metadata/0.23/
    spec: zipp 0 (>=0.5)
    target: "[[Product/zipp]]"
UNDECLARED:
  - declared: zipp >=0.5, written when 0.x was the newest
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-1]]"
  - declared: zipp >=0.5, written when 0.x was the newest
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-2]]"
  - declared: zipp >=0.5, written when 0.x was the newest
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-3.15.0]]"
  - declared: zipp >=0.5, written when 0.x was the newest
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-3.20.2]]"
  - declared: zipp >=0.5, written when 0.x was the newest
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-3.23.1]]"
  - declared: zipp >=0.5, written when 0.x was the newest
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-3.6.0]]"
  - declared: zipp >=0.5, written when 0.x was the newest
    source: https://pypi.org/project/importlib-metadata/0.23/
    target: "[[Release/zipp-4]]"
---

importlib-metadata 0, latest patch 0.23, released 2018-05-17.
