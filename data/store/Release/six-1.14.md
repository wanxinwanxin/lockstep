---
type: Release
cycle: "1.14"
latest: 1.14.0
lts: false
name: six-1.14
product: six
registry_source: https://pypi.org/project/six/1.14.0/
released:
  __type: date
  value: 2020-01-15
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/six/1.14.0/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/six/1.14.0/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/six/1.14.0/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/six/1.14.0/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/six/1.14.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/six/1.14.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/six-1.15]]"
RELEASE_OF:
  - "[[Product/six]]"
REQUIRES:
  - evidence: changelog
    source: https://github.com/benjaminp/six/blob/main/CHANGES
    spec: Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12)
    target: "[[Product/python]]"
---

six 1.14, latest patch 1.14.0, released 2020-01-15.
