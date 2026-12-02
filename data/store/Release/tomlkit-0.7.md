---
type: Release
cycle: "0.7"
latest: 0.7.2
lts: false
name: tomlkit-0.7
needs:
  - enum34<2.0,>=1.1; python_version >= "2.7" and python_version < "2.8"
  - functools32<4.0.0,>=3.2.3; python_version >= "2.7" and python_version < "2.8"
  - typing<4.0,>=3.6; python_version >= "2.7" and python_version < "2.8" or python_version >= "3.4" and python_version < "3.5"
product: tomlkit
registry_source: https://pypi.org/project/tomlkit/0.7.2/
released:
  __type: date
  value: 2020-07-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/tomlkit-0.8]]"
RELEASE_OF:
  - "[[Product/tomlkit]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tomlkit/0.7.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/tomlkit/0.7.2/
    target: "[[Release/python-3.15]]"
---

tomlkit 0.7, latest patch 0.7.2, released 2020-07-31.
