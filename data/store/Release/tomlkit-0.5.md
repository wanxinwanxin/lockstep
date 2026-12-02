---
type: Release
cycle: "0.5"
latest: 0.5.11
lts: false
name: tomlkit-0.5
needs:
  - enum34<2.0,>=1.1; python_version >= "2.7" and python_version < "2.8"
  - functools32<4.0.0,>=3.2.3; python_version >= "2.7" and python_version < "2.8"
  - typing<4.0,>=3.6; python_version >= "2.7" and python_version < "2.8" or python_version >= "3.4" and python_version < "3.5"
product: tomlkit
registry_source: https://pypi.org/project/tomlkit/0.5.11/
released:
  __type: date
  value: 2018-11-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/tomlkit-0.6]]"
RELEASE_OF:
  - "[[Product/tomlkit]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.5.11/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tomlkit/0.5.11/
    target: "[[Release/python-3.9]]"
---

tomlkit 0.5, latest patch 0.5.11, released 2018-11-07.
