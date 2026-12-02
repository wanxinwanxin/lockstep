---
type: Release
cycle: "2.1"
latest: 2.1.3
lts: false
name: flask-limiter-2.1
needs:
  - limits>=2.3
product: flask-limiter
registry_source: https://pypi.org/project/flask-limiter/2.1.3/
released:
  __type: date
  value: 2022-01-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/flask-2.3]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flask-limiter-2.2]]"
RELEASE_OF:
  - "[[Product/flask-limiter]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.1.3/
    spec: Flask 2.0–2.3 (>=2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.1.3/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/flask-3.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.1.3/
    target: "[[Release/python-3.15]]"
---

Flask-Limiter 2.1, latest patch 2.1.3, released 2022-01-16.
