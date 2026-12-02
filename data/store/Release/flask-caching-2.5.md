---
type: Release
cycle: "2.5"
latest: 2.5.1
lts: false
name: flask-caching-2.5
needs:
  - cachelib>=0.17.0
product: flask-caching
registry_source: https://pypi.org/project/flask-caching/2.5.1/
released:
  __type: date
  value: 2026-08-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-caching/2.5.1/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-caching/2.5.1/
    target: "[[Release/flask-3.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-caching/2.5.1/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-caching/2.5.1/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-caching/2.5.1/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-caching/2.5.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-caching/2.5.1/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/flask-caching]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-caching/2.5.1/
    spec: Flask 3.0–3.1 (>=3.0)
    target: "[[Product/flask]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-caching/2.5.1/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

Flask-Caching 2.5, latest patch 2.5.1, released 2026-08-24.
