---
type: Release
cycle: "3.12"
latest: "3.12"
lts: false
name: flask-limiter-3.12
needs:
  - limits>=3.13
  - ordered-set<5,>4
product: flask-limiter
registry_source: https://pypi.org/project/flask-limiter/3.12/
released:
  __type: date
  value: 2025-03-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/flask-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/python-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/rich-12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/rich-13.9.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/rich-13.9.4]]"
NEXT:
  - "[[Release/flask-limiter-4.0]]"
RELEASE_OF:
  - "[[Product/flask-limiter]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    spec: Flask 2.0–3.1 (>=2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.12/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.12/
    spec: rich 12–13.9.4 (<14,>=12)
    target: "[[Product/rich]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/flask-limiter/3.12/
    target: "[[Release/python-3.15]]"
---

Flask-Limiter 3.12, latest patch 3.12, released 2025-03-15.
