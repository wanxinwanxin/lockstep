---
type: Release
cycle: "2.0"
latest: 2.0.4
lts: false
name: flask-limiter-2.0
needs:
  - limits>=2
product: flask-limiter
registry_source: https://pypi.org/project/flask-limiter/2.0.4/
released:
  __type: date
  value: 2021-11-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/flask-2.3]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flask-limiter-2.1]]"
RELEASE_OF:
  - "[[Product/flask-limiter]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.0.4/
    spec: Flask 2.0–2.3 (>=2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.0.4/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/flask-3.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/flask-limiter/2.0.4/
    target: "[[Release/python-3.15]]"
---

Flask-Limiter 2.0, latest patch 2.0.4, released 2021-11-27.
