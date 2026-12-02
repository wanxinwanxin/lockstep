---
type: Release
cycle: "3.1"
latest: 3.1.9
lts: false
name: werkzeug-3.1
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/3.1.9/
released:
  __type: date
  value: 2024-10-31
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/markupsafe-3.0]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    target: "[[Release/python-3.9]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/3.1.9/
    spec: MarkupSafe 2.1–3.0 (>=2.1.1)
    target: "[[Product/markupsafe]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.1.9/
    spec: Python 3.9–3.15
    target: "[[Product/python]]"
---

Werkzeug 3.1, latest patch 3.1.9, released 2024-10-31.
