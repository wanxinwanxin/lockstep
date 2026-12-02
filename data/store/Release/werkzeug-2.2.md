---
type: Release
cycle: "2.2"
latest: 2.2.3
lts: false
name: werkzeug-2.2
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/2.2.3/
released:
  __type: date
  value: 2022-07-23
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/werkzeug-2.3]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/2.2.3/
    spec: MarkupSafe 2.1 (>=2.1.1)
    target: "[[Product/markupsafe]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.2.3/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MarkupSafe >=2.1.1, written when 2.x was the newest
    source: https://pypi.org/project/werkzeug/2.2.3/
    target: "[[Release/markupsafe-3.0]]"
---

Werkzeug 2.2, latest patch 2.2.3, released 2022-07-23.
