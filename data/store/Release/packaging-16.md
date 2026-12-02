---
type: Release
cycle: "16"
latest: "16.8"
lts: false
name: packaging-16
product: packaging
registry_source: https://pypi.org/project/packaging/16.8/
released:
  __type: date
  value: 2016-01-19
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/pyparsing-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/packaging-17]]"
RELEASE_OF:
  - "[[Product/packaging]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    spec: pyparsing 2.2–2.4 (any)
    target: "[[Product/pyparsing]]"
  - evidence: classifier
    source: https://pypi.org/project/packaging/16.8/
    spec: Python none
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/packaging/16.8/
    spec: six 1.11–1.17 (any)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: pyparsing any, written when 2.x was the newest
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/pyparsing-3.0]]"
  - declared: pyparsing any, written when 2.x was the newest
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/pyparsing-3.1]]"
  - declared: pyparsing any, written when 2.x was the newest
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/pyparsing-3.2]]"
  - declared: pyparsing any, written when 2.x was the newest
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/pyparsing-3.3]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.6]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.2, 3.3, 3.4
    source: https://pypi.org/project/packaging/16.8/
    target: "[[Release/python-3.9]]"
---

packaging 16, latest patch 16.8, released 2016-01-19.
