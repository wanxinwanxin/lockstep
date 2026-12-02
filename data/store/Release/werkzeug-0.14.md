---
type: Release
cycle: "0.14"
latest: 0.14.1
lts: false
name: werkzeug-0.14
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/0.14.1/
released:
  __type: date
  value: 2017-12-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/werkzeug/0.14.1/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/werkzeug-0.15]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: changelog
    source: https://pypi.org/project/Werkzeug/0.15.0/
    spec: Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Werkzeug 0.15.0 is the first release for Python 3.10)
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/werkzeug/0.14.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/werkzeug/0.14.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/werkzeug/0.14.1/
    target: "[[Release/python-3.9]]"
---

Werkzeug 0.14, latest patch 0.14.1, released 2017-12-31.
