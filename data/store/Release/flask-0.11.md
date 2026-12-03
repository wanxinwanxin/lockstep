---
type: Release
cycle: "0.11"
latest: 0.11.1
lts: false
name: flask-0.11
product: flask
registry_source: https://pypi.org/project/flask/0.11.1/
released:
  __type: date
  value: 2016-05-29
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-6.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/itsdangerous-0.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/jinja2-2.10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/jinja2-2.10.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/jinja2-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-0.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-0.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-0.16]]"
NEXT:
  - "[[Release/flask-0.12]]"
RELEASE_OF:
  - "[[Product/flask]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    spec: click 6.7 (>=2.0)
    target: "[[Product/click]]"
  - evidence: changelog
    source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
    spec: itsdangerous 0.24 (itsdangerous 2.1 removed its json module, which Flask before 2.0 imports; Flask 2.0.0 is the first release for itsdangerous 2.1)
    target: "[[Product/itsdangerous]]"
  - evidence: changelog
    source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
    spec: Jinja2 2.10.1–2.11 (Jinja2 3.1 removed Markup and escape, which Flask before 2.0 imports from it; Flask 2.0.0 is the first release for Jinja2 3.1)
    target: "[[Product/jinja2]]"
  - evidence: classifier
    source: https://pypi.org/project/flask/0.11.1/
    spec: Python none
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/0.11.1/
    spec: Werkzeug 0.14–0.16 (>=0.7)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-7.0]]"
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-7.1]]"
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-8.0]]"
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-8.1]]"
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-8.2]]"
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-8.3]]"
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-8.4]]"
  - declared: click >=2.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/click-8.5]]"
  - declared: itsdangerous >=0.21, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/itsdangerous-1.1]]"
  - declared: itsdangerous >=0.21, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/itsdangerous-2.0]]"
  - declared: Jinja2 >=2.4, written when 2.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/jinja2-3.0]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.6]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/python-3.9]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-1.0]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-2.0]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-2.1]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-2.2]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-2.3]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-3.0]]"
  - declared: Werkzeug >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/flask/0.11.1/
    target: "[[Release/werkzeug-3.1]]"
---

Flask 0.11, latest patch 0.11.1, released 2016-05-29.
