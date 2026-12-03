---
type: Release
cycle: "4.3"
latest: 4.3.0
lts: false
name: flask-httpauth-4.3
product: flask-httpauth
registry_source: https://pypi.org/project/flask-httpauth/4.3.0/
released:
  __type: date
  value: 2021-05-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/python-3.9]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-0.14]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-0.15]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-0.16]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-1.0]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-2.0]]"
NEXT:
  - "[[Release/flask-httpauth-4.4]]"
RELEASE_OF:
  - "[[Product/flask-httpauth]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    spec: Flask 0.10–1.1 (any)
    target: "[[Product/flask]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: wheel
    source: https://github.com/miguelgrinberg/Flask-HTTPAuth/blob/main/CHANGES.md
    spec: Werkzeug 0.14–2.0 (Werkzeug 2.1 removed werkzeug.security.safe_str_cmp, which this release imports; Flask-HTTPAuth 4.4.0 is the first release for Werkzeug 2.1)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-2.0]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-2.1]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-2.2]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-2.3]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-3.0]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-httpauth/4.3.0/
    target: "[[Release/flask-3.1]]"
---

Flask-HTTPAuth 4.3, latest patch 4.3.0, released 2021-05-01.
