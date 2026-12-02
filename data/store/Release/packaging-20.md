---
type: Release
cycle: "20"
latest: "20.9"
lts: false
name: packaging-20
product: packaging
registry_source: https://pypi.org/project/packaging/20.9/
released:
  __type: date
  value: 2020-01-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/pyparsing-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/packaging-21]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/20.9/
    spec: pyparsing 2.2–2.4 (>=2.0.2)
    target: "[[Product/pyparsing]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/20.9/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/pyparsing-3.0]]"
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/pyparsing-3.1]]"
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/pyparsing-3.2]]"
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/pyparsing-3.3]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/packaging/20.9/
    target: "[[Release/python-3.15]]"
---

packaging 20, latest patch 20.9, released 2020-01-06.
