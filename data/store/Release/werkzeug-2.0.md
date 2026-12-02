---
type: Release
cycle: "2.0"
latest: 2.0.3
lts: false
name: werkzeug-2.0
needs:
  - dataclasses; python_version < "3.7"
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/2.0.3/
released:
  __type: date
  value: 2021-05-11
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/werkzeug-2.1]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.0.3/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
---

Werkzeug 2.0, latest patch 2.0.3, released 2021-05-11.
