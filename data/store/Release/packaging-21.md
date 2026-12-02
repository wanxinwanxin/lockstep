---
type: Release
cycle: "21"
latest: "21.3"
lts: false
name: packaging-21
product: packaging
registry_source: https://pypi.org/project/packaging/21.3/
released:
  __type: date
  value: 2021-07-03
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/pyparsing-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/pyparsing-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/pyparsing-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/pyparsing-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/pyparsing-3.3]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-22]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/21.3/
    spec: pyparsing 2.2–3.3 (!=3.0.5,>=2.0.2)
    target: "[[Product/pyparsing]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/21.3/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/packaging/21.3/
    target: "[[Release/python-3.15]]"
---

packaging 21, latest patch 21.3, released 2021-07-03.
