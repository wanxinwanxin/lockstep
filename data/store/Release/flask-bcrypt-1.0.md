---
type: Release
cycle: "1.0"
latest: 1.0.1
lts: false
name: flask-bcrypt-1.0
needs:
  - bcrypt>=3.1.1
product: flask-bcrypt
registry_source: https://pypi.org/project/flask-bcrypt/1.0.1/
released:
  __type: date
  value: 2022-04-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-2.3]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.9]]"
RELEASE_OF:
  - "[[Product/flask-bcrypt]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    spec: Flask 0.10–2.3 (any)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    spec: Python 3.7–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Flask any, written when 2.x was the newest
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-3.0]]"
  - declared: Flask any, written when 2.x was the newest
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/flask-3.1]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-bcrypt/1.0.1/
    target: "[[Release/python-3.15]]"
---

Flask-Bcrypt 1.0, latest patch 1.0.1, released 2022-04-01.
