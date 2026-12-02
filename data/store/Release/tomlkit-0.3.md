---
type: Release
cycle: "0.3"
latest: 0.3.0
lts: false
name: tomlkit-0.3
needs:
  - enum34<2.0,>=1.1; python_version >= "2.7" and python_version < "2.8"
  - typing<4.0,>=3.6; (python_version >= "2.7" and python_version < "2.8") or (python_version >= "3.4" and python_version < "3.5")
product: tomlkit
registry_source: https://pypi.org/project/tomlkit/0.3.0/
released:
  __type: date
  value: 2018-07-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/tomlkit-0.4]]"
RELEASE_OF:
  - "[[Product/tomlkit]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.3.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/tomlkit/0.3.0/
    target: "[[Release/python-3.9]]"
---

tomlkit 0.3, latest patch 0.3.0, released 2018-07-20.
