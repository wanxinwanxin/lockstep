---
type: Release
cycle: "2.3"
latest: 2.3.8
lts: false
name: werkzeug-2.3
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/2.3.8/
released:
  __type: date
  value: 2023-04-25
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/werkzeug-3.0]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/2.3.8/
    spec: MarkupSafe 2.1 (>=2.1.1)
    target: "[[Product/markupsafe]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.3.8/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MarkupSafe >=2.1.1, written when 2.x was the newest
    source: https://pypi.org/project/werkzeug/2.3.8/
    target: "[[Release/markupsafe-3.0]]"
---

Werkzeug 2.3, latest patch 2.3.8, released 2023-04-25.
