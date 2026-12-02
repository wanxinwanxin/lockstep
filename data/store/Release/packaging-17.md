---
type: Release
cycle: "17"
latest: "17.1"
lts: false
name: packaging-17
product: packaging
registry_source: https://pypi.org/project/packaging/17.1/
released:
  __type: date
  value: 2018-02-28
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/pyparsing-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/packaging-18]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    spec: pyparsing 2.2–2.4 (>=2.0.2)
    target: "[[Product/pyparsing]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/17.1/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/17.1/
    spec: six 1.11–1.17 (any)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/pyparsing-3.0]]"
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/pyparsing-3.1]]"
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/pyparsing-3.2]]"
  - declared: pyparsing >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/pyparsing-3.3]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/packaging/17.1/
    target: "[[Release/python-3.9]]"
---

packaging 17, latest patch 17.1, released 2018-02-28.
