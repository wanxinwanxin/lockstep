---
type: Release
cycle: "0.13"
latest: 0.13.0
lts: false
name: pytest-flask-0.13
product: pytest-flask
registry_source: https://pypi.org/project/pytest-flask/0.13.0/
released:
  __type: date
  value: 2018-10-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-3.10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-3.2.5]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-0.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-0.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-0.16]]"
NEXT:
  - "[[Release/pytest-flask-0.14]]"
RELEASE_OF:
  - "[[Product/pytest-flask]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    spec: Flask 0.10–1.1 (any)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    spec: pytest 3.2.5–3.10.1 (>=3.6 or any)
    target: "[[Product/pytest]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest-flask/0.13.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest-flask/0.13.0/
    spec: Werkzeug 0.14–0.16 (>=0.7)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-2.0]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-2.1]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-2.2]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-2.3]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-3.0]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/flask-3.1]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-4]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-5]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-6.1.2]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-6.2.5]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-7.0.1]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-7.4.4]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-8.2.2]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-8.3.5]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-8.4.2]]"
  - declared: pytest >=3.6 or any, written when 3.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/pytest-9]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/python-3.9]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-1.0]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-2.0]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-2.1]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-2.2]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-2.3]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-3.0]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest-flask/0.13.0/
    target: "[[Release/werkzeug-3.1]]"
---

pytest-flask 0.13, latest patch 0.13.0, released 2018-10-01.
