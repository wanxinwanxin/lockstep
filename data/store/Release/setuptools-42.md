---
type: Release
cycle: "42"
latest: 42.0.2
lts: false
name: setuptools-42
product: setuptools
registry_source: https://pypi.org/project/setuptools/42.0.2/
released:
  __type: date
  value: 2019-11-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/setuptools-43]]"
RELEASE_OF:
  - "[[Product/setuptools]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/setuptools/42.0.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/setuptools/42.0.2/
    target: "[[Release/python-3.9]]"
---

setuptools 42, latest patch 42.0.2, released 2019-11-23.
